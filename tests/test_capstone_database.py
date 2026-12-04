import sqlite3
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "shop.db"


@pytest.fixture
def readonly_db():
    """Open the shop database in read-only mode."""
    connection = sqlite3.connect(
        DB_PATH.resolve().as_uri() + "?mode=ro",
        uri=True
    )
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA query_only = ON")

    yield connection

    connection.close()


@pytest.mark.xfail(
    strict=True,
    reason="Known data-quality defect: some orders reference non-existent customers."
)
def test_every_order_references_an_existing_customer(readonly_db):
    """
    Every order.customer_id must match an existing customers.id.

    Expected result source: Capstone database integrity rule 1.
    """
    orphaned_orders = readonly_db.execute("""
        SELECT orders.id, orders.customer_id
        FROM orders
        LEFT JOIN customers
            ON orders.customer_id = customers.id
        WHERE customers.id IS NULL
    """).fetchall()

    assert orphaned_orders == [], (
        f"Found orders referencing non-existent customers: "
        f"{[dict(row) for row in orphaned_orders]}"
    )


@pytest.mark.xfail(
    strict=True,
    reason="Known data-quality defect: duplicate customer email addresses exist."
)
def test_customer_email_addresses_are_unique(readonly_db):
    """
    Each customer must have a unique email address.

    Expected result source: Capstone database integrity rule 2.
    """
    duplicates = readonly_db.execute("""
        SELECT
            LOWER(TRIM(email)) AS normalized_email,
            COUNT(*) AS occurrences,
            GROUP_CONCAT(id) AS customer_ids
        FROM customers
        GROUP BY LOWER(TRIM(email))
        HAVING COUNT(*) > 1
    """).fetchall()

    assert duplicates == [], (
        f"Found duplicate customer email addresses: "
        f"{[dict(row) for row in duplicates]}"
    )
