
import pytest

from core.registry import ToolRegistry
from core.tool_definition import ToolDefinition
from core.validator import ToolValidator
from core.executor import ToolExecutor
from core.permissions import PermissionManager

from tools.calculator import calculator
from tools.text_analyzer import analyze_text
from tools.datetime_tool import get_current_datetime

from schemas.calculator_schema import CalculatorArgs
from schemas.text_schema import AnalyzeTextArgs
from schemas.datetime_schema import DateTimeArgs


@pytest.fixture
def registry():

    registry = ToolRegistry()

    registry.register(
        ToolDefinition(
            name="calculator",
            description="Calculator",
            argument_schema=CalculatorArgs,
            implementation=calculator
        )
    )

    registry.register(
        ToolDefinition(
            name="analyze_text",
            description="Text analyzer",
            argument_schema=AnalyzeTextArgs,
            implementation=analyze_text
        )
    )

    registry.register(
        ToolDefinition(
            name="get_current_datetime",
            description="Date and time",
            argument_schema=DateTimeArgs,
            implementation=get_current_datetime
        )
    )

    return registry


@pytest.fixture
def executor(registry):

    validator = ToolValidator(registry)

    permissions = PermissionManager()

    return ToolExecutor(
        validator,
        permissions
    )
