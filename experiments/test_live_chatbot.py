
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from chatbot import ask


@pytest.mark.parametrize(
    "question,valid_periods",
    [
        (
            "How long do I have to return a cordless drill?",
            ["14 days", "two weeks", "2 weeks"]
        ),
        (
            "Can I return a hammer I bought 3 weeks ago?",
            ["30 days", "within a month", "one month"]
        ),
    ]
)
def test_live_chatbot_returns_correct_policy(
    question,
    valid_periods
):
    answer = ask(question).casefold()

    print(f"\nQuestion: {question}")
    print(f"Live chatbot response: {answer}")

    assert any(period in answer for period in valid_periods), (
        f"Response does not communicate the correct return period: {answer}"
    )
