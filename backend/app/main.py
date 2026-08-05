# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

"""Application entry point.

Builds the FastAPI application and attaches the API routes.

The React interface is not served from here during development. Vite serves
it on its own port and forwards ``/api`` to this process, which means the
browser only ever talks to one origin and no cross-origin permission has to
be opened. In production the built files are served as static assets.
"""

from fastapi import FastAPI

from app.api.routes import router
from app.config import get_settings

TITLE = "Repository Service for TUF Webapp"
DESCRIPTION = "Read-only web view of a TUF repository managed by RSTUF"


def create_app() -> FastAPI:
    """Build the application.

    A factory rather than a module-level object, so importing this module
    does nothing on its own. Settings are read when the application is
    built, which lets a test build one with an environment of its choosing,
    and keeps a bad environment from breaking an unrelated import.

    Served with ``uvicorn app.main:create_app --factory``.
    """
    get_settings()  # Fail here, at startup, if the environment is wrong.

    app = FastAPI(
        title=TITLE,
        description=DESCRIPTION,
        version="0.1.0",
        docs_url="/docs",
    )
    app.include_router(router)
    return app
