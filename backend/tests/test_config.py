# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

"""Settings are read from the environment, and checked at startup."""

import pytest
from pydantic import ValidationError

from app.config import get_settings
from app.main import create_app


def test_reads_every_setting_from_the_environment(monkeypatch):
    monkeypatch.setenv("RSTUF_METADATA_URL", "http://metadata.test/")
    monkeypatch.setenv("RSTUF_API_URL", "http://api.test/")
    get_settings.cache_clear()

    settings = get_settings()

    assert settings.metadata_url == "http://metadata.test/"
    assert settings.api_url == "http://api.test/"
    assert settings.trusted_root is None


def test_refuses_to_start_without_a_metadata_url(monkeypatch):
    """A missing required value stops the process, rather than surfacing
    later as a confusing failure on the first request."""
    monkeypatch.delenv("RSTUF_METADATA_URL", raising=False)
    get_settings.cache_clear()

    with pytest.raises(ValidationError):
        create_app()
