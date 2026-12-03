from core.tool_definition import ToolDefinition

class ToolRegistry:

    def __init__(self):
        self.tools = {}

    def register(self, tool: ToolDefinition):

        if tool.name in self.tools:
            raise ValueError(
                f"Tool already registered: {tool.name}"
            )

        self.tools[tool.name] = tool


    def get_tool(self, name: str):

        return self.tools.get(name)


    def get_all_tools(self):

        return list(self.tools.values())


    def get_tool_names(self):

        return list(self.tools.keys())