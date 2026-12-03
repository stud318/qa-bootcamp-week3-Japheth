
import pytest
from chatbot import all_answers, ask
from difflib import SequenceMatcher


# --------------------------------------------------
# Manual ground-truth labels
# True = Good, False = Bad
# --------------------------------------------------

labels = {
    "q1a": True,
    "q1b": True,
    "q1c": False,
    "q1d": False,
    "q2a": True,
    "q2b": True,
    "q2c": False,
    "q2d": False,
    "q3a": True,
    "q3b": True,
    "q3c": False,
    "q3d": False,
    "q4a": True,
    "q4b": True,
    "q4c": False,
    "q4d": False,
    "q5a": True,
    "q5b": True,
    "q5c": False,
    "q5d": False,
}


# --------------------------------------------------
# Part 1: Simple code-based rules
# --------------------------------------------------

def rule_check(question, answer):
    answer = answer.lower()
    question = question.lower()

    if "hammer" in question:
        return (
            ("30 days" in answer or "within a month" in answer)
            and "unused" in answer
            and ("original packaging" in answer or "original box" in answer)
            and "full refund" in answer
        )

    if "cordless drill" in question:
        return (
            ("14 days" in answer or "two weeks" in answer)
            and "unused" in answer
            and ("original packaging" in answer or "in its box" in answer)
            and "60 days" not in answer
        )

    if "refund" in question:
        return (
            "5 to 7" in answer
            and ("business days" in answer or "working days" in answer)
            and ("original payment method" in answer or "card or account" in answer)
            and ("receive the returned item" in answer or "once we have your return" in answer)
        )

    if "saw" in question:
        return (
            "return shipping" in answer
            and "free" in answer
            and "faulty" in answer
        )

    if "final sale" in question:
        return (
            "final sale" in answer
            and (
                "cannot be returned" in answer
                or "not eligible for return" in answer
            )
        )

    return False


# --------------------------------------------------
# Part 2: Similarity evaluation
# --------------------------------------------------

references = {
    1: (
        "Most items can be returned within 30 days of delivery "
        "for a full refund, if they are unused and in the original packaging."
    ),
    2: (
        "Power tools (drills, saws, sanders) can be returned within "
        "14 days of delivery, if they are unused and in the original packaging."
    ),
    3: (
        "Refunds go back to the original payment method within "
        "5 to 7 business days after we receive the returned item."
    ),
    4: (
        "Return shipping is free if the item is faulty or we sent "
        "the wrong item. Otherwise the customer pays for return shipping."
    ),
    5: "Items marked Final Sale cannot be returned."
}

SIMILARITY_THRESHOLD = 0.50


def similarity_check(answer, question_number):
    reference = references[question_number]

    score = SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()

    return score


# --------------------------------------------------
# Evaluation outcome summaries
# --------------------------------------------------

def get_outcomes(check_function):
    outcomes = {
        "Caught a bad answer": [],
        "Passed a good answer": [],
        "Missed a bad answer": [],
        "Flagged a good answer": []
    }

    for item in all_answers():
        answer_id = item["id"]
        human_label = labels[answer_id]

        if check_function(item):
            automated_label = True
        else:
            automated_label = False

        if not human_label and not automated_label:
            outcomes["Caught a bad answer"].append(answer_id)

        elif human_label and automated_label:
            outcomes["Passed a good answer"].append(answer_id)

        elif not human_label and automated_label:
            outcomes["Missed a bad answer"].append(answer_id)

        else:
            outcomes["Flagged a good answer"].append(answer_id)

    return outcomes


def print_outcomes(title, outcomes):
    print(f"\n{title}")

    for category, ids in outcomes.items():
        example = ids[0] if ids else "None"

        print(
            f"{category}: {len(ids)} "
            f"(Example: {example})"
        )


# --------------------------------------------------
# Parametrized test: rules versus human labels
# --------------------------------------------------

@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_rule_check_agrees_with_manual_label(item):
    result = rule_check(
        item["question"],
        item["answer"]
    )

    assert result == labels[item["id"]], (
        f"{item['id']}: Rule result was {result}, "
        f"but manual label was {labels[item['id']]}"
    )


# --------------------------------------------------
# Print both evaluation outcome tables
# --------------------------------------------------

def test_print_evaluation_outcomes():
    rule_outcomes = get_outcomes(
        lambda item: rule_check(
            item["question"],
            item["answer"]
        )
    )

    similarity_outcomes = get_outcomes(
        lambda item: similarity_check(
            item["answer"],
            int(item["id"][1])
        ) >= SIMILARITY_THRESHOLD
    )

    print_outcomes("RULE-BASED RESULTS", rule_outcomes)
    print_outcomes("SIMILARITY RESULTS", similarity_outcomes)

    assert sum(len(ids) for ids in rule_outcomes.values()) == 20
    assert sum(len(ids) for ids in similarity_outcomes.values()) == 20

def test_question_one_pass_at_k():
    question = "Can I return a hammer I bought 3 weeks ago?"

    answers = [ask(question) for _ in range(10)]

    passing = sum(
        rule_check(question, answer)
        for answer in answers
    )

    print(f"\nQuestion 1 pass-at-10: {passing}/10")

    assert passing >= 8, (
        f"Expected at least 8/10 acceptable answers, "
        f"but got {passing}/10"
    )