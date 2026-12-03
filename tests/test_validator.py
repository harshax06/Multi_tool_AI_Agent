
import pytest


def test_valid_tool(registry):

    from core.validator import ToolValidator

    validator = ToolValidator(registry)

    tool, arguments = validator.validate(
        "calculator",
        {
            "operation": "multiply",
            "a": 10,
            "b": 20
        }
    )

    assert tool.name == "calculator"

    assert arguments.a == 10


def test_unknown_tool(registry):

    from core.validator import ToolValidator

    validator = ToolValidator(registry)

    with pytest.raises(ValueError):

        validator.validate(
            "unknown_tool",
            {}
        )


def test_invalid_arguments(registry):

    from core.validator import ToolValidator

    validator = ToolValidator(registry)

    with pytest.raises(ValueError):

        validator.validate(
            "calculator",
            {
                "operation": "hello",
                "a": 10,
                "b": 20
            }
        )
