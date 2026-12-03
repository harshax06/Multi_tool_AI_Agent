
def test_calculator_execution(executor):

    result = executor.execute(
        "calculator",
        {
            "operation": "multiply",
            "a": 10,
            "b": 20
        }
    )

    assert result == 200


def test_text_execution(executor):

    result = executor.execute(
        "analyze_text",
        {
            "text": "Python is easy."
        }
    )

    assert result["word_count"] == 3


def test_invalid_execution(executor):

    import pytest

    with pytest.raises(ValueError):

        executor.execute(
            "unknown_tool",
            {}
        )
