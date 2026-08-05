# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

"""Fixtures shared by every test.

The client lives here rather than in each test file, so there is one place
to change when the application grows an argument.
"""

import pytest
from fastapi.testclient import TestClient

from app.config import get_settings
from app.main import create_app


@pytest.fixture
def client(monkeypatch) -> TestClient:
    """A test client with the environment the application requires.

    ``get_settings`` caches its answer, so the cache is cleared here. Without
    that, the first test to run would fix the settings for all the rest.
    """
    monkeypatch.setenv("RSTUF_METADATA_URL", "http://metadata.test/")
    get_settings.cache_clear()
    return TestClient(create_app())
