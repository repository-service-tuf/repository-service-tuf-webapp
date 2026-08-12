# Repository Service for TUF Webapp

> [!NOTE]
> This service is in Experimental stage.

Repository Service for TUF Webapp is part of
[Repository Service for TUF](https://github.com/repository-service-tuf/repository-service-tuf).

A read-only web view of a TUF repository managed by RSTUF. The backend fetches
the repository's signed metadata, verifies it with
[python-tuf](https://github.com/theupdateframework/python-tuf), and shapes the
result into small JSON for the interface to draw. It stores nothing and changes
nothing: altering a repository is the RSTUF API's job, done with an operator's
own credentials.

The repository holds both halves:

```
backend/     the API: reads a repository, verifies it, answers with JSON
frontend/    the interface: React and TypeScript, built by Vite
```

## Development tools

- Python >= 3.13
- pip
- Pipenv
- Docker

## Getting the source code

[Fork](https://docs.github.com/en/get-started/quickstart/fork-a-repo) the
repository on
[GitHub](https://github.com/repository-service-tuf/repository-service-tuf-webapp)
and [clone](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
it to your machine:

```console
git clone git@github.com:YOUR-USERNAME/repository-service-tuf-webapp.git
```

Add a
[remote](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/configuring-a-remote-for-a-fork)
and [sync](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork)
regularly, so your fork stays current:

```console
git remote add upstream https://github.com/repository-service-tuf/repository-service-tuf-webapp
git checkout main
git fetch upstream
git merge upstream/main
```

## Installing project requirements

The backend uses [Pipenv](https://pipenv.pypa.io/en/latest/) to manage its
virtual environment.

```console
cd backend
pipenv install --dev --deploy
```

`--deploy` fails when `Pipfile.lock` has drifted from `Pipfile`, so a
dependency added without relocking is caught here rather than resolving to
something else later.

`Pipfile.lock` is generated on Linux, deliberately. Relocking on Windows
resolves for that machine and drops what it cannot install, which removes
`uvloop` and the hashes an image needs to pin it. The marker on that line
names the platform it belongs to, so an install works on either.

### Managing requirements

```console
pipenv install {package}        # the service needs it at runtime
pipenv install --dev {package}  # only the tests or the linters need it
```

Relock on Linux, or in a container, so the lockfile keeps the entries every
platform needs. From `backend/`:

```console
docker run --rm -v "$PWD:/w" -w /w python:3.13-slim \
  bash -c "pip install -q pipenv && pipenv lock"
```

## Running the checks

The Makefile carries the long commands. `make help` prints them all.

```console
make setup   # install the dependencies
make tests   # run the tests
make lint    # the linters CI runs, in the order it runs them
```

`make tests-docker` runs the suite on Linux, where nothing skips.

To start the service, name a repository for it to read and run:

```console
export RSTUF_METADATA_URL=https://example.org/metadata/
make run-dev
```

## Running checks with pre-commit

`pre-commit` runs the linters CI runs, before a commit is made rather than
after it is pushed. It arrives with the development requirements.

```console
pre-commit install
```

The configuration sits at the repository root, because `pre-commit` resolves
paths from the root of the git repository. Each Python hook is scoped to
`backend/`, so the interface is unaffected by them.

## Contributing

Commits must carry a `Signed-off-by` line, per the
[DCO](https://developercertificate.org/). `git commit -s` adds it.

Please keep a pull request under 500 lines where the change allows it.
