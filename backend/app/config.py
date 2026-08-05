# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

"""Settings, read from environment variables.

Nothing is hardcoded, so one container image serves every deployment. Each
name is prefixed with ``RSTUF_``: the field ``metadata_url`` is read from
``RSTUF_METADATA_URL``.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings validated once, when the application starts.

    A missing or malformed value stops the process there and then. That is
    better than starting up and failing later on a request, where the cause
    is much harder to see.
    """

    model_config = SettingsConfigDict(env_prefix="RSTUF_")

    metadata_url: str
    """Base URL the signed TUF metadata is served from. Required."""

    trusted_root: str | None = None
    """Base64 trust anchor, in the form the RSTUF client stores it.

    Unset, the anchor is taken from the RSTUF API instead. That is weaker,
    because it then arrives from the same deployment being checked.
    """

    api_url: str | None = None
    """Base URL of the RSTUF API. Unset hides the repository status."""

    request_timeout_seconds: float = 10.0
    """Ceiling on any single request this service makes."""


@lru_cache
def get_settings() -> Settings:
    """Return the settings, reading the environment only on first call."""
    return Settings()
