# QA Bootcamp – Week 3 Capstone

## Project overview

This repository contains the Week 3 QA Bootcamp exercises and capstone work. The capstone focuses on testing chatbot behaviour, AI-agent actions, database integrity, and automated test execution.

## Environment setup

Requirements:

- Python 3.9 or newer
- pip
- Git

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Project structure

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml
├── data/
├── experiments/
│   └── test_live_chatbot.py
├── sql/
├── src/
│   ├── chatbot.py
│   └── agent.py
├── tests/
│   ├── test_capstone_ai.py
│   ├── test_capstone_database.py
│   └── test_setup.py
├── pytest.ini
└── requirements.txt
```

## Test strategy

The project separates stable regression tests from experiments.

### 1. Main regression suite

Run all regression tests:

```bash
pytest
```

Run with detailed output:

```bash
pytest tests/ -v -s
```

Show expected failures and their explanations:

```bash
pytest -rx
```

The main suite covers:

| Test file                         | Coverage                                                     |
| --------------------------------- | ------------------------------------------------------------ |
| `tests/test_capstone_ai.py`       | Chatbot return-policy answers and AI-agent actions           |
| `tests/test_capstone_database.py` | Database referential integrity and duplicate customer emails |
| `tests/test_setup.py`             | Python environment readiness                                 |

### 2. Expected failures

Known defects are marked with `pytest.mark.xfail(strict=True)`.

This allows the suite to document existing product defects without treating them as unexpected test failures.

The strict setting is important: if a test unexpectedly passes, pytest reports it as a failure. This signals that the defect may have been fixed and the expected-failure marker should be reviewed.

The current known issues include:

- Chatbot answers omitting mandatory return conditions.
- Incorrect return periods for some products.
- An unsupported free-replacement promise.
- An agent triggering an unauthorized action for a delivered order.
- An order-status lookup unexpectedly changing order status.
- Refund amounts being passed as strings rather than numeric values.
- Orders referencing customers that do not exist.
- Duplicate customer email addresses.

### 3. Live chatbot experiment

Live chatbot responses can vary between runs. These checks are therefore kept outside the stable regression suite.

Run the experiment separately:

```bash
pytest experiments/test_live_chatbot.py --count=5 -v -s
```

The experiment checks whether the chatbot consistently communicates the correct return periods. Repeated runs help reveal inconsistent responses that may not appear in a single test execution.

These experiments are not included in the default CI regression run.

## Database testing

Database integrity tests use a read-only SQLite connection. They identify data-quality problems without modifying the database.

## Continuous integration

GitHub Actions runs the main pytest regression suite when changes are pushed.

Workflow location:

```text
.github/workflows/tests.yml
```

The workflow:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Runs pytest.

The CI result should be checked in the GitHub Actions tab after pushing the branch.

## Current local test result

Latest verified local regression result:

```text
3 passed, 8 xfailed
```

There were no unexpected failures.

This result represents the current known state of the application; expected failures remain documented rather than hidden.
