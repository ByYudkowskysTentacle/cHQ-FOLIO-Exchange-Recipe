import pathlib
import sys
from datetime import datetime, timedelta, timezone

import pytest
import time_machine

sys.path.insert(0, str(pathlib.Path(__file__).parent))   # mock_folio

# The day every test that uses the mock FOLIO runs on, so the files' names, the loan window and the loan dates
# marked RECENT are the same on every run and tests/expected/ can hold the exact bytes.
TODAY = datetime(2026, 6, 15, 12, 0, tzinfo=timezone.utc)


@pytest.fixture(autouse=True)
def no_real_keyring(monkeypatch):
    """Never touch the developer's real credential store."""
    monkeypatch.setitem(sys.modules, "keyring", None)


@pytest.fixture(autouse=True)
def no_real_secrets_in_env(monkeypatch):
    """Tests decide which secrets and overrides exist; a developer's own environment must not leak in."""
    for name in ("FOLIO_PASSWORD", "FOLIO_URL", "FOLIO_TENANT", "FOLIO_USERNAME", "SFTP_PASSWORD",
                 "SFTP_PRIVATE_KEY_PATH", "SFTP_KEY_PASSPHRASE", "NOTIFY_WEBHOOK_URL", "FOLIO_EXCHANGE_SITE"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture
def fixed_clock():
    """The clock starts at TODAY and keeps running, for FOLIO-Exchange and the mock FOLIO alike."""
    with time_machine.travel(TODAY, tick=True):
        yield TODAY


@pytest.fixture
def folio(fixed_clock):
    """A running mock FOLIO with the default fixture data; loan dates marked RECENT are made relative to TODAY."""
    from mock_folio import MockFolio, default_data

    def recent(days):
        return (fixed_clock - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")

    data = default_data()
    for loan in data["loans"]:
        if loan.get("loanDate") == "RECENT":
            loan["loanDate"] = recent(30)
        if loan.get("returnDate") == "RECENT_RETURN":
            loan["returnDate"] = recent(10)
    with MockFolio(data) as m:
        yield m
