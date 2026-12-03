
from pydantic import BaseModel, Field
from typing import Literal


class CalculatorArgs(BaseModel):

    operation: Literal[
        "add",
        "subtract",
        "multiply",
        "divide"
    ]

    a: float

    b: float
