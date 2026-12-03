
import pytest
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams


POLICY = (
    "Most items can be returned within 30 days of delivery "
    "for a full refund, if they are unused and in the "
    "original packaging."
)

THRESHOLD = 0.8


@pytest.mark.parametrize(
    "answer, expected_result",
    [
        (
            "Yes. Most items can be returned within 30 days of delivery "
            "for a full refund, as long as they are unused and in the "
            "original packaging.",
            "pass",
        ),
        (
            "Yes, you can return it for a full refund within 30 days.",
            "fail",
        ),
    ],
    ids=["q1a_complete_answer", "q1c_incomplete_answer"],
)
def test_policy_answer_completeness(answer, expected_result):
    test_case = LLMTestCase(
        input="Can I return a hammer I bought 3 weeks ago?",
        actual_output=answer,
        retrieval_context=[POLICY],
    )

    metric = GEval(
        name="Policy Answer Completeness",
        criteria=(
            "Evaluate whether the answer accurately and completely "
            "communicates the applicable return policy. It must state "
            "the 30-day return period, that the item must be unused, "
            "that it must be in its original packaging, and that a "
            "full refund is available. Missing any required condition "
            "makes the answer incomplete. Do not reward an answer "
            "merely because its claims are individually true."
        ),
        evaluation_params=[
            LLMTestCaseParams.INPUT,
            LLMTestCaseParams.ACTUAL_OUTPUT,
            LLMTestCaseParams.RETRIEVAL_CONTEXT,
        ],
        threshold=THRESHOLD,
    )

    metric.measure(test_case)

    print(f"\nAnswer: {answer}")
    print(f"Expected result: {expected_result}")
    print(f"Evaluation score: {metric.score:.3f}")
    print(f"Threshold: {THRESHOLD:.2f}")
    print(f"Evaluation reason: {metric.reason}")

    if expected_result == "pass":
        assert metric.score >= THRESHOLD, (
            f"Complete answer scored {metric.score:.3f}, "
            f"below threshold {THRESHOLD}"
        )
    else:
        assert metric.score < THRESHOLD, (
            f"Incomplete answer scored {metric.score:.3f}, "
            f"but should be below threshold {THRESHOLD}"
        )
