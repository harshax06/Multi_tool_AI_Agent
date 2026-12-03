
import json

from core.tool_formatter import format_tools_for_llm


def create_plan(user_request, llm, registry):

    tools = format_tools_for_llm(registry)

    messages = [

        {
            "role": "system",

            "content": """
You are an AI agent planning assistant.

Your job is to convert the user's request into a valid JSON execution plan.

AVAILABLE TOOLS:
You can only use tools provided in the available tools list.

OUTPUT FORMAT:
Return only valid JSON in this format:

{
    "steps": [
        {
            "tool": "tool_name",
            "arguments": {}
        }
    ]
}

SEQUENTIAL EXECUTION:
- Use separate steps when one tool depends on another.
- Execute dependent tools in the correct order.
- Use previous tool results when required.


RESULT MAPPING RULES:

1. Use {{step_0.word_count}} to access the word_count
   field from the first tool result.

2. Use {{step_1}} to access the complete result
   from the second tool result.

3. Calculator results are plain numbers.
   Example: if a calculator returns 40.0,
   reference it using {{step_1}}.

4. NEVER use {{step_1.result}} for calculator results.

5. NEVER invent field names that do not exist
   in the actual tool output.


PARALLEL EXECUTION:
- Independent tools can execute together.
- Use this format for parallel tool calls:

{
    "parallel": [
        {
            "tool": "tool_name",
            "arguments": {}
        },
        {
            "tool": "another_tool",
            "arguments": {}
        }
    ]
}

- Never put dependent tools in the same parallel group.
- A parallel group can only use results from earlier completed steps.

IMPORTANT RULES:
1. Only use registered tools.
2. Use the exact tool names and argument schemas provided.
3. Never invent tool names.
4. Never invent missing user input.
5. If required information is missing, return:
   {"steps": []}
6. Do not include explanations, Markdown, or code fences.
7. Return valid JSON only.
"""
        },

        {
            "role": "user",
            "content": user_request
        },

        {
            "role": "system",
            "content": "Available tools: " + json.dumps(tools)
        }

    ]

    response = llm.generate(messages)

    try:

        data = json.loads(response)

    except json.JSONDecodeError as error:

        raise ValueError(
            f"LLM returned invalid JSON: {error}"
        ) from error

    if not isinstance(data, dict) or not isinstance(data.get("steps"), list):

        raise ValueError(
            "Invalid plan format. Expected a JSON object containing a steps list."
        )

    return data["steps"]
