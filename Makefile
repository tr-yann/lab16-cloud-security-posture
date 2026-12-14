.PHONY: lint test fmt scan

lint:
ruff check .
ruff format --check .

fmt:
ruff check --fix .
ruff format .

test:
pytest -q

scan:
bandit -r . -x tests
semgrep scan --config auto
