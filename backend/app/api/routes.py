# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

"""The HTTP endpoints the frontend calls.

Every route here is a GET. This service reads a TUF repository and changes
nothing in it; writing is the RSTUF API's job, done with an operator's own
credentials.

Routes stay thin on purpose. They accept a request, hand it to the layer
that does the work, and turn a failure into an HTTP status. Keeping the
work out of here means it can be tested without a web server.
"""

from fastapi import APIRouter

router = APIRouter()
v1 = APIRouter(prefix="/api/v1", tags=["metadata"])


@router.get("/healthz", tags=["ops"])
def healthz() -> dict[str, str]:
    """Report that the process is alive.

    Polled by the container orchestrator, not by the browser. It says
    nothing about the state of the TUF repository.
    """
    return {"status": "ok"}


router.include_router(v1)
