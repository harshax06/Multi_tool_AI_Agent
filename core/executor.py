
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import (
    ThreadPoolExecutor,
    TimeoutError
)

class ToolExecutor:

    def __init__(self, validator, permission_manager):

        self.validator = validator
        self.permission_manager = permission_manager

    def execute(
        self,
        tool_name,
        arguments,
        user_role="PUBLIC"
    ):

        # 1. Validate tool and arguments
        tool, validated_arguments = (
            self.validator.validate(
                tool_name,
                arguments
            )
        )

        # 2. Check user permission
        self.permission_manager.check_permission(
            user_role,
            tool.permission
        )

        # 3. Confirmation check
        self.request_confirmation(
            tool,
            validated_arguments.model_dump()
        )

        # 4. Execute tool
        result = tool.implementation(
            **validated_arguments.model_dump()
        )

        # 5. Return result
        return result


    def execute_parallel(self, tool_calls, user_role="PUBLIC"):

        with ThreadPoolExecutor(max_workers=5) as pool:

            futures = []

            for call in tool_calls:

                future = pool.submit(
                    self.execute,
                    call["tool"],
                    call["arguments"],
                    user_role
                )

                futures.append(future)

            results = []

            for future in futures:

                results.append(future.result())

            return results


    def execute_with_timeout(self, tool_name, arguments, user_role="PUBLIC"):

        tool = self.validator.registry.get_tool(tool_name)

        if tool is None:
            raise ValueError(f"Unknown tool: {tool_name}")

        pool = ThreadPoolExecutor(max_workers=1)

        future = pool.submit(
            self.execute,
            tool_name,
            arguments,
            user_role
        )

        try:

            result = future.result(
                timeout=tool.timeout
            )

            return result

        except TimeoutError:

            future.cancel()

            raise TimeoutError(
                f"Tool '{tool_name}' exceeded "
                f"{tool.timeout} seconds"
            )

        finally:

            pool.shutdown(
                wait=False,
                cancel_futures=True
            )


    def request_confirmation(self, tool, arguments):

        if not tool.requires_confirmation:
            return True

        print("\nSensitive action requested!")

        print("Tool:", tool.name)

        print("Arguments:", arguments)

        answer = input(
            "Do you approve this action? (yes/no): "
        )

        if answer.strip().lower() != "yes":

            raise PermissionError(
                "User denied the action"
            )

        return True


