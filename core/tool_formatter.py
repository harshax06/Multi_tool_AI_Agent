
def format_tools_for_llm(registry):

    formatted_tools = []

    for tool in registry.get_all_tools():

        formatted_tools.append({

            "type": "function",

            "function": {

                "name": tool.name,

                "description": tool.description,

                "parameters": tool.argument_schema.model_json_schema()

            }

        })

    return formatted_tools
