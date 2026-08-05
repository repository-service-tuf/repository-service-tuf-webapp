# Short names for long commands. `make help` prints them all: `make tests`
# runs the tests, `make run-dev` starts the service on this machine.
# None of it is needed to build or ship the service; it only saves typing.

.PHONY: all tests reformat precommit coverage run-dev help

all: help

reformat:  ## Reformat code with black and isort
	black -l 79 .
	isort -l79 --profile black .

tests:  ## Run all tests
	tox -r

precommit:  ## Install and run pre-commit hooks
	pre-commit install
	pre-commit run --all-files --show-diff-on-failure

coverage:  ## Run tests with coverage
	coverage report
	coverage html -i

run-dev:  ## Serve the API on http://localhost:8000
	uvicorn app.main:create_app --factory --reload

help:  ## Show this message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-14s\033[0m %s\n", $$1, $$2}'
