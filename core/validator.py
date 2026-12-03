
from pydantic import ValidationError


class ToolValidator:

    def __init__(self, registry):
        self.registry = registry

    def validate(self, tool_name, arguments):

        # 1. Check whether tool exists
        tool = self.registry.get_tool(tool_name)

        if tool is None:
            raise ValueError(
                f"Unknown tool: {tool_name}"
            )

        # 2. Validate arguments using Pydantic
        try:
            validated_arguments = (
                tool.argument_schema.model_validate(arguments)
            )

        except ValidationError as error:
            raise ValueError(
                f"Invalid arguments: {error}"
            ) from error

        # 3. Return tool and validated arguments
        return tool, validated_arguments
