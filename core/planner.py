
import json

from core.tool_formatter import format_tools_for_llm


def create_plan(user_request, llm, registry):

    tools = format_tools_for_llm(registry)

    messages = [
        {
            "role": "system",
            "content": (
                "You are a tool planning assistant. "
                "Use available tools when necessary. "
                "Return a plan as JSON with a steps array. "
                "Each step must contain tool and arguments. "
                "Only use registered tools. "
                "Never invent tool names or arguments."
            )
        },
        {
            "role": "user",
            "content": user_request
        }
    ]

    tool_descriptions = json.dumps(tools)

    messages.append({
        "role": "system",
        "content": f"Available tools: {tool_descriptions}"
    })

    response = llm.generate(messages)

    data = json.loads(response)

    return data["steps"]
