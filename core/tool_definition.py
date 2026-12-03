
from dataclasses import dataclass
from typing import Callable, Type


@dataclass
class ToolDefinition:

    name: str

    description: str

    argument_schema: Type

    implementation: Callable

    permission: str = "PUBLIC"

    requires_confirmation: bool = False

    timeout: int = 10
