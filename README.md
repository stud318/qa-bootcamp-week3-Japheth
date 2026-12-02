## Run the tests

Activate your virtual environment, then run the complete test suite:

```bash
pytest -v
```

To run individual test files:

```bash
pytest tests/test_api.py -v
pytest tests/test_cart.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_pytest_basics.py -v
pytest tests/test_shop_data.py -v
```

## Test coverage

| File                              | What it tests                                                                                                    |
| --------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `tests/test_setup.py`             | Checks that the Python environment is ready.                                                                     |
| `tests/test_api.py`               | Checks API product responses, status codes and product data.                                                     |
| `tests/test_cart.py`              | Tests adding products to a cart and rejection of requests with missing quantities.                               |
| `tests/test_profile_validator.py` | Tests profile notification validation using different input cases.                                               |
| `tests/test_pytest_basics.py`     | Covers basic pytest assertions and parameterized tests.                                                          |
| `tests/test_shop_data.py`         | Checks database integrity: orders must reference existing customers, and customer emails must not be duplicated. |
| `tests/conftest.py`               | Provides shared pytest fixtures for cart creation, cleanup and read-only SQLite database access.                 |

## Database data-quality checks

The SQL queries are stored in `sql/data-quality.sql` and are executed by the tests in `tests/test_shop_data.py`.

The checks currently identify:

- Three orders referencing customer IDs that do not exist.
- Two duplicate customer email groups.

These failures indicate existing data-quality issues in `data/shop.db`. The tests report the violations rather than modifying the database.

The cart fixture also performs cleanup after each test by deleting the created cart, including when a test fails.
