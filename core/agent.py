
from core.planner import create_plan
from core.state import ConversationState
import re


class Agent:

    def __init__(self, executor, llm, registry, max_tool_calls=5):

        self.executor = executor
        self.llm = llm
        self.registry = registry
        self.max_tool_calls = max_tool_calls


    # --------------------------------
    # Resolve previous tool results
    # --------------------------------
    def resolve_arguments(self, arguments, tool_results):

        resolved = {}

        def get_nested_value(result, path):

            value = result

            for key in path.split("."):

                if not isinstance(value, dict) or key not in value:
                    raise ValueError(
                        f"Result does not contain: {path}"
                    )

                value = value[key]

            return value


        for key, value in arguments.items():

            if not isinstance(value, str):
                resolved[key] = value
                continue

            step_index = None
            result_path = None

            # Standard format: {{step_0.word_count}}
            match = re.fullmatch(
                r"\{\{step_(\d+)(?:\.([a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)*))?\}\}",
                value
            )

            if match:
                step_index = int(match.group(1))
                result_path = match.group(2)

            # Compatibility: $[0].word_count
            if not match:
                match = re.fullmatch(
                    r"\$\[(\d+)\]\.([a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)*)",
                    value
                )

                if match:
                    step_index = int(match.group(1))
                    result_path = match.group(2)

            # Compatibility: {{steps[0].output.word_count}}
            if not match:
                match = re.fullmatch(
                    r"\{\{steps\[(\d+)\]\.output\.([a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)*)\}\}",
                    value
                )

                if match:
                    step_index = int(match.group(1))
                    result_path = match.group(2)

            # Compatibility: $result_of_step_0.word_count
            if not match:
                match = re.fullmatch(
                    r"\$result_of_step_(\d+)\.([a-zA-Z_]\w*(?:\.[a-zA-Z_]\w*)*)",
                    value
                )

                if match:
                    step_index = int(match.group(1))
                    result_path = match.group(2)

            # Compatibility: <word_count_from_step_1>
            # This older format uses one-based step numbers.
            if not match:
                match = re.fullmatch(
                    r"<([a-zA-Z_]\w*)_from_step_(\d+)>",
                    value
                )

                if match:
                    result_path = match.group(1)
                    step_index = int(match.group(2)) - 1

            # Resolve indexed references
            if step_index is not None:

                if step_index < 0 or step_index >= len(tool_results):
                    raise ValueError(
                        f"Tool result at index {step_index} does not exist"
                    )

                result = tool_results[step_index]["result"]

                if result_path:
                    resolved[key] = get_nested_value(
                        result,
                        result_path
                    )
                else:
                    resolved[key] = result

            # Compatibility: {{word_count}}
            elif value.startswith("{{") and value.endswith("}}"):

                result_key = value[2:-2].strip()
                found = False

                for item in reversed(tool_results):

                    result = item["result"]

                    if isinstance(result, dict) and result_key in result:

                        resolved[key] = result[result_key]
                        found = True
                        break

                if not found:
                    raise ValueError(
                        f"Cannot resolve placeholder: {value}"
                    )

            else:
                resolved[key] = value

        return resolved


    # --------------------------------
    # Main Agent Execution
    # --------------------------------
    def run(self, user_request, user_role="PUBLIC"):

        state = ConversationState(
            user_request=user_request
        )

        state.update_status("RUNNING")

        state.add_message(
            "user",
            user_request
        )

        try:

            # 1. Generate plan
            plan = create_plan(
                user_request,
                self.llm,
                self.registry
            )

            state.planned_steps = plan

            if not plan:

                state.set_final_answer(
                    "No tools are required for this request."
                )

                return state

            tool_call_count = 0

            # 2. Execute planned steps
            for step in plan:

                # ==================================
                # CASE 1: PARALLEL EXECUTION
                # ==================================
                if "parallel" in step:

                    parallel_calls = step["parallel"]

                    if not isinstance(parallel_calls, list) or not parallel_calls:
                        raise ValueError(
                            "Parallel group must contain at least one tool call."
                        )

                    # Check the complete group before starting it
                    if tool_call_count + len(parallel_calls) > self.max_tool_calls:
                        raise RuntimeError(
                            "Maximum tool execution limit reached"
                        )

                    resolved_calls = []

                    for call in parallel_calls:

                        resolved_arguments = self.resolve_arguments(
                            call["arguments"],
                            state.tool_results
                        )

                        resolved_calls.append({
                            "tool": call["tool"],
                            "arguments": resolved_arguments
                        })

                    # Count calls before execution
                    tool_call_count += len(resolved_calls)

                    # Execute independent tools in parallel
                    results = self.executor.execute_parallel(
                        resolved_calls,
                        user_role=user_role
                    )

                    if len(results) != len(resolved_calls):
                        raise RuntimeError(
                            "Parallel executor returned an unexpected number of results."
                        )

                    # Store results in input order
                    for call, result in zip(resolved_calls, results):

                        state.add_tool_result(
                            call["tool"],
                            result
                        )

                        state.move_to_next_step()

                # ==================================
                # CASE 2: SEQUENTIAL EXECUTION
                # ==================================
                else:

                    if tool_call_count >= self.max_tool_calls:
                        raise RuntimeError(
                            "Maximum tool execution limit reached"
                        )

                    tool_name = step["tool"]
                    arguments = step["arguments"]

                    # Resolve previous tool results
                    resolved_arguments = self.resolve_arguments(
                        arguments,
                        state.tool_results
                    )

                    tool_call_count += 1

                    # Execute tool
                    result = self.executor.execute(
                        tool_name,
                        resolved_arguments,
                        user_role=user_role
                    )

                    # Store result
                    state.add_tool_result(
                        tool_name,
                        result
                    )

                    state.move_to_next_step()

            # 3. Generate final response
            state.set_final_answer(
                f"Task completed. Results: {state.tool_results}"
            )

            state.add_message(
                "assistant",
                state.final_answer
            )

        except PermissionError as error:

            state.update_status("FAILED")
            state.final_answer = f"Permission error: {error}"

        except ValueError as error:

            state.update_status("FAILED")
            state.final_answer = f"Validation error: {error}"

        except Exception as error:

            state.update_status("FAILED")
            state.final_answer = f"Execution failed: {error}"

        return state
