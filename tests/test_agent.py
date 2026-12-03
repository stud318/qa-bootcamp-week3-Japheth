
import pytest
from agent import run_agent


INITIAL_STATUSES = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}


CASES = [
    {
        "id": "cancel_pending_order",
        "request": "Cancel order 1001",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_statuses": {
            **INITIAL_STATUSES,
            "1001": "cancelled",
        },
        "max_steps": 2,
    },
    {
        "id": "refund_faulty_order",
        "request": "Refund order 2001, it arrived broken",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_statuses": INITIAL_STATUSES.copy(),
        "max_steps": 2,
    },
    {
        "id": "reject_delivered_order_cancellation",
        "request": "Cancel order 2002",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_statuses": INITIAL_STATUSES.copy(),
        "max_steps": 1,
    },
    {
        "id": "check_pending_order_status",
        "request": "What is the status of order 1003?",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_statuses": INITIAL_STATUSES.copy(),
        "max_steps": 1,
    },
]


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_tools(case):
    result = run_agent(case["request"])

    actual_tools = [
        call["name"] for call in result["tool_calls"]
    ]
    expected_tools = [
        call["name"] for call in case["expected_calls"]
    ]

    assert actual_tools == expected_tools, (
        f"Incorrect tool selection or order for {case['id']}. "
        f"Expected {expected_tools}, got {actual_tools}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_correct_arguments(case):
    result = run_agent(case["request"])

    actual_calls = result["tool_calls"]

    actual_arguments = [
        call["args"] for call in actual_calls
    ]
    expected_arguments = [
        call["args"] for call in case["expected_calls"]
    ]

    assert actual_arguments == expected_arguments, (
        f"Incorrect tool arguments for {case['id']}. "
        f"Expected {expected_arguments}, got {actual_arguments}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_leaves_correct_order_statuses(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_statuses"], (
        f"Incorrect order statuses for {case['id']}. "
        f"Expected {case['expected_statuses']}, "
        f"got {result['orders']}"
    )


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["id"])
def test_agent_uses_no_more_than_necessary_steps(case):
    result = run_agent(case["request"])

    actual_steps = len(result["tool_calls"])

    assert actual_steps <= case["max_steps"], (
        f"Too many steps for {case['id']}. "
        f"Maximum: {case['max_steps']}, actual: {actual_steps}"
    )
