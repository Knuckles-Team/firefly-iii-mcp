import secrets
from unittest.mock import MagicMock

import pytest


@pytest.fixture
def mock_api_client():
    client = MagicMock()
    client.get_about.return_value = {"data": {"version": "6.4.17"}}
    return client


@pytest.fixture
def synthetic_token():
    """A synthetic API token generated at runtime: no credential literal exists."""
    return secrets.token_urlsafe(16)
