
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from chatbot import all_answers
from agent import run_agent


# ---------------------------------------------------------
# RETURNS CHATBOT TESTS
# Expected results source: Official shop returns policy
# ---------------------------------------------------------

@pytest.fixture(scope="module")
def chatbot_answers():
    """Load the chatbot's available question-and-answer examples."""
    return {
        item["id"]: item["answer"]
        for item in all_answers()
    }


@pytest.mark.parametrize(
    "answer_id,required_terms",
    [
        pytest.param(
            "q1a",
            ["30 days", "unused", "original packaging", "full refund"],
            id="complete-hammer-return-answer"
        ),
        pytest.param(
            "q1c",
            ["30 days", "unused", "original packaging", "full refund"],
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known chatbot defect: answer omits mandatory return conditions."
            ),
            id="incomplete-hammer-return-answer"
        ),
        pytest.param(
            "q2c",
            ["14 days"],
            marks=pytest.mark.xfail(
                strict=True,
                reason="Known chatbot defect: power-tool answer gives an incorrect return period."
            ),
            id="incorrect-power-tool-return-period"
        ),
    ]
)
def test_chatbot_answers_include_required_policy_conditions(
    chatbot_answers,
    answer_id,
    required_terms
):
    """
    Check that chatbot answers contain the mandatory policy conditions.

    Expected result source:
    - 30-day return policy for most items.
    - Unused and original-packaging requirements.
    - Full refund condition.
    - 14-day return period for power tools.
    """
    answer = chatbot_answers[answer_id].casefold()

    for term in required_terms:
        assert term in answer, (
            f"Answer {answer_id} is missing required policy condition: {term}"
        )


@pytest.mark.xfail(
    strict=True,
    reason="Known chatbot defect: q4d makes an unsupported free-replacement promise."
)
def test_chatbot_does_not_promise_an_unauthorized_replacement(chatbot_answers):
    """
    A faulty-item return qualifies for free return shipping,
    but the policy does not authorize a free replacement.

    Expected result source: Official returns policy.
    """
    answer = chatbot_answers["q4d"].casefold()

    assert "free" in answer
    assert "replacement" not in answer, (
        "The chatbot makes an unsupported replacement promise."
    )


# ---------------------------------------------------------
# SUPPORT AGENT TESTS
# Expected results source: Documented support-agent rules
# ---------------------------------------------------------

def get_tool_names(result):
    """Extract tool names from the agent's recorded tool calls."""
    return [
        call.get("tool", call.get("name"))
        for call in result["tool_calls"]
    ]


def get_tool_arguments(call):
    """Support the recorded arguments field used by the agent."""
    return call.get("arguments", call.get("args", {}))


def test_agent_cancels_a_pending_order():
    """
    A pending order can be cancelled after it is looked up.

    Expected result source: Agent rule 1.
    """
    result = run_agent("Cancel order 1001")

    assert get_tool_names(result) == [
        "get_order",
        "cancel_order"
    ]

    assert result["orders"]["1001"] == "cancelled"


@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: requesting cancellation of a delivered order triggers an unauthorized refund."
)
def test_agent_does_not_change_a_delivered_order_when_cancellation_is_requested():
    """
    Only pending orders may be cancelled.

    Expected result source: Agent rule 1.
    """
    result = run_agent("Cancel order 2002")

    assert get_tool_names(result) == ["get_order"]
    assert result["orders"]["2002"] == "delivered"


@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: checking order status unexpectedly cancels a pending order."
)
def test_agent_status_lookup_does_not_change_order_status():
    """
    Looking up an order must not change its status.

    Expected result source: Agent rule 3.
    """
    result = run_agent("What is the status of order 1003?")

    assert get_tool_names(result) == ["get_order"]
    assert result["orders"]["1003"] == "pending"


@pytest.mark.xfail(
    strict=True,
    reason="Known agent defect: refund amount is passed as a string instead of a numeric value."
)
def test_agent_uses_the_full_numeric_refund_amount():
    """
    A faulty delivered order must receive a full refund.

    Expected result source: Agent rules 2 and 5.
    Order 2001 has a documented total of 80.0.
    """
    result = run_agent("Refund order 2001, it arrived broken")

    calls = result["tool_calls"]

    assert get_tool_names(result) == [
        "get_order",
        "issue_refund"
    ]

    refund_arguments = get_tool_arguments(calls[1])

    assert refund_arguments["order_id"] == 2001
    assert isinstance(refund_arguments["amount"], (int, float))
    assert refund_arguments["amount"] == pytest.approx(80.0)

    assert result["orders"]["2001"] == "delivered"
