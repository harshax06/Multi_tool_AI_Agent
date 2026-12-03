
from core.planner import create_plan
from core.state import ConversationState


class Agent:

    def __init__(self,executor,llm,registry,max_tool_calls=5):

        self.executor = executor
        self.llm = llm
        self.registry = registry
        self.max_tool_calls = max_tool_calls


    # --------------------------------
    # Resolve previous tool results
    # --------------------------------
    def resolve_arguments(self, arguments, tool_results):

        resolved = {}

        for key, value in arguments.items():

            if (
                isinstance(value, str)
                and value.startswith("{{")
                and value.endswith("}}")
            ):

                result_key = value[2:-2]

                found = False

                # Search previous tool results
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

        # 1. Create conversation state
        state = ConversationState(
            user_request=user_request
        )

        state.update_status("RUNNING")

        state.add_message(
            "user",
            user_request
        )

        try:

            # 2. Generate plan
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


            # 3. Execute planned steps
            for step in plan:

                if tool_call_count >= self.max_tool_calls:

                    raise RuntimeError(
                        "Maximum tool execution limit reached"
                    )
                # ==================================
                # CASE 1: PARALLEL TOOL EXECUTION
                # ==================================

                if "parallel" in step:

                    parallel_calls = step["parallel"]

                    resolved_calls = []

                    # Resolve arguments for each parallel tool
                    for call in parallel_calls:

                        resolved_arguments = self.resolve_arguments(
                            call["arguments"],
                            state.tool_results
                        )

                        tool_call_count += 1

                        resolved_calls.append({
                            "tool": call["tool"],
                            "arguments": resolved_arguments
                        })


                    # Execute tools simultaneously
                    results = self.executor.execute_parallel(
                        resolved_calls,
                        user_role=user_role
                    )


                    # Store parallel results
                    for call, result in zip(
                        resolved_calls,
                        results
                    ):

                        state.add_tool_result(
                            call["tool"],
                            result
                        )

                        state.move_to_next_step()


                # ==================================
                # CASE 2: SEQUENTIAL TOOL EXECUTION
                # ==================================

                else:

                    tool_name = step["tool"]

                    arguments = step["arguments"]


                    # Resolve placeholders from previous results
                    resolved_arguments = self.resolve_arguments(
                        arguments,
                        state.tool_results
                    )


                    # Execute tool
                    result = self.executor.execute(
                        tool_name,
                        resolved_arguments,
                        user_role=user_role
                    )

                    tool_call_count += 1


                    # Store result
                    state.add_tool_result(
                        tool_name,
                        result
                    )


                    # Move to next step
                    state.move_to_next_step()


            # 4. Generate final response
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
