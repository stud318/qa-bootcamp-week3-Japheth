
from pathlib import Path


SQL_FILE = (
    Path(__file__).resolve().parents[1]
    / "sql"
    / "data-quality.sql"
)


def load_queries():
    content = SQL_FILE.read_text(encoding="utf-8")
    return [
        query.strip()
        for query in content.split(";")
        if query.strip()
    ]


def test_every_order_has_a_customer(db):
    query = load_queries()[0]

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} orders without an existing customer: "
        f"{violations}"
    )


def test_no_duplicate_customer_emails(db):
    query = load_queries()[1]

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} duplicate customer email groups: "
        f"{violations}"
    )
