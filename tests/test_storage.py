"""Tests of the storage: transactions in and out of the database."""

from datetime import date
from decimal import Decimal

import pytest

from ledger import storage
from ledger.db import Account


@pytest.fixture
def db(session):
    """The test session, with one account called `checking`."""
    session.add(Account(name="checking"))
    session.commit()
    return session


def test_add_and_load_a_transaction(db):
    added = storage.add_transaction(
        db, "checking", Decimal("-12.50"), "groceries", "market", date(2026, 3, 1)
    )

    assert added.id is not None
    assert storage.load_transactions(db) == [added]


def test_import_csv(db, tmp_path):
    path = tmp_path / "transactions.csv"
    path.write_text(
        "date,account,description,category,amount\n"
        "2026-01-01,checking,salary,salary,2000.00\n"
        "2026-01-02,checking,market,groceries,-65.15\n"
        "2026-01-03,savings,interest,interest,1.60\n"
    )

    count = storage.import_csv(db, path)

    assert count == 3
    assert len(storage.load_transactions(db)) == 3


def test_an_unknown_account_is_refused(db):
    with pytest.raises(ValueError, match="no account"):
        storage.add_transaction(
            db, "nowhere", Decimal("-5.00"), "groceries", "market", date(2026, 3, 1)
        )

    assert storage.load_transactions(db) == []


def test_a_fraction_of_a_cent_is_refused(db):
    with pytest.raises(ValueError, match="decimals"):
        storage.add_transaction(
            db, "checking", Decimal("10.005"), "groceries", "market", date(2026, 3, 1)
        )

    assert storage.load_transactions(db) == []
