
import pytest

from tools.calculator import calculator
from tools.text_analyzer import analyze_text


def test_calculator_add():

    assert calculator("add", 10, 20) == 30


def test_calculator_multiply():

    assert calculator("multiply", 10, 5) == 50


def test_calculator_divide_by_zero():

    with pytest.raises(ValueError):

        calculator("divide", 10, 0)


def test_text_analyzer():

    result = analyze_text(
        "Python is easy. AI is interesting!"
    )

    assert result["word_count"] == 6

    assert result["sentence_count"] == 2


def test_empty_text():

    with pytest.raises(ValueError):

        analyze_text("")
