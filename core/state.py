
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ConversationState:

    user_request: str

    planned_steps: list = field(default_factory=list)

    current_step: int = 0

    tool_results: list = field(default_factory=list)

    conversation_history: list = field(default_factory=list)

    final_answer: str = ""

    execution_status: str = "PENDING"


    def add_tool_result(self, tool_name, result):

        self.tool_results.append({
            "tool": tool_name,
            "result": result
        })


    def add_message(self, role, content):

        self.conversation_history.append({
            "role": role,
            "content": content
        })


    def update_status(self, status):

        self.execution_status = status


    def move_to_next_step(self):

        self.current_step += 1


    def set_final_answer(self, answer):

        self.final_answer = answer
        self.execution_status = "COMPLETED"
