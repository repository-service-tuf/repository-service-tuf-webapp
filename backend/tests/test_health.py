# SPDX-FileCopyrightText: 2026 Repository Service for TUF Contributors
#
# SPDX-License-Identifier: MIT

"""The application starts, and answers the check an orchestrator makes."""


def test_reports_that_the_process_is_alive(client):
    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_publishes_interactive_documentation(client):
    """The docs page is how a reviewer sees the API without reading code."""
    assert client.get("/docs").status_code == 200
