
from tools.calculator import calculator
from tools.text_analyzer import analyze_text
from tools.datetime_tool import get_current_datetime

from schemas.calculator_schema import CalculatorArgs
from schemas.text_schema import AnalyzeTextArgs
from schemas.datetime_schema import DateTimeArgs

from core.tool_definition import ToolDefinition
from core.registry import ToolRegistry
from core.validator import ToolValidator
from core.permissions import PermissionManager
from core.executor import ToolExecutor
from core.llm_client import LLMClient
from core.agent import Agent


def main():

    # --------------------------------
    # 1. Create Tool Registry
    # --------------------------------
    registry = ToolRegistry()

    # --------------------------------
    # 2. Define Tools
    # --------------------------------

    calculator_tool = ToolDefinition(
        name="calculator",
        description="Perform addition, subtraction, multiplication, and division.",
        argument_schema=CalculatorArgs,
        implementation=calculator,
        permission="PUBLIC",
        requires_confirmation=False,
        timeout=10
    )

    text_tool = ToolDefinition(
        name="analyze_text",
        description="Analyze text and return word count, character count, and sentence count.",
        argument_schema=AnalyzeTextArgs,
        implementation=analyze_text,
        permission="PUBLIC",
        requires_confirmation=False,
        timeout=10
    )

    datetime_tool = ToolDefinition(
        name="get_current_datetime",
        description="Get the current date, time, and day.",
        argument_schema=DateTimeArgs,
        implementation=get_current_datetime,
        permission="PUBLIC",
        requires_confirmation=False,
        timeout=10
    )

    # --------------------------------
    # 3. Register Tools
    # --------------------------------

    registry.register(calculator_tool)
    registry.register(text_tool)
    registry.register(datetime_tool)

    print("Registered tools:", registry.get_tool_names())

    # --------------------------------
    # 4. Create Tool Validator
    # --------------------------------

    validator = ToolValidator(registry)

    # --------------------------------
    # 5. Create Permission Manager
    # --------------------------------

    permission_manager = PermissionManager()

    # --------------------------------
    # 6. Create Tool Executor
    # --------------------------------

    executor = ToolExecutor(
        validator,
        permission_manager
    )

    # --------------------------------
    # 7. Initialize LLM Client
    # --------------------------------

    llm = LLMClient()

    # --------------------------------
    # 8. Create Agent
    # --------------------------------

    agent = Agent(
        executor=executor,
        llm=llm,
        registry=registry
    )

    # --------------------------------
    # 9. Get User Request
    # --------------------------------

    user_request = input("\nWhat would you like me to do? ")

    # --------------------------------
    # 10. Run Agent
    # --------------------------------

    result = agent.run(
        user_request=user_request,
        user_role="PUBLIC"
    )

    # --------------------------------
    # 11. Display Result
    # --------------------------------

    print("\n========== AGENT RESULT ==========")

    print("Status:", result.execution_status)

    print("Tool Results:", result.tool_results)

    print("Final Answer:", result.final_answer)

    print("==================================")


if __name__ == "__main__":
    main()
