
from core.state import ConversationState


def test_conversation_state():

    state = ConversationState(
        user_request="Calculate 10 * 20"
    )

    state.update_status("RUNNING")

    state.add_tool_result(
        "calculator",
        200
    )

    state.move_to_next_step()

    state.set_final_answer(
        "The answer is 200"
    )

    assert state.current_step == 1

    assert state.tool_results[0]["result"] == 200

    assert state.execution_status == "COMPLETED"

    assert state.final_answer == "The answer is 200"


def test_states_have_independent_lists():

    first = ConversationState("First request")

    second = ConversationState("Second request")

    first.add_message("user", "Hello")

    assert len(first.conversation_history) == 1

    assert len(second.conversation_history) == 0
