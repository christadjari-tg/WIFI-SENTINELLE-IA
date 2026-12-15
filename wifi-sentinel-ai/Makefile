.PHONY: install db-up run test lint
install:
	python -m pip install -e ".[dev]"
db-up:
	docker compose up -d db
run:
	sentinel serve
test:
	pytest
lint:
	ruff check .
	ruff format --check .
