venv:
	python3 -m venv .venv
	./.venv/bin/pip install -r requirements.txt

install:
	$(venv)
	./.venv/bin/pip install -r requirements.txt

test:
	./.venv/bin/pytest

lint:
	./.venv/bin/black .
	./.venv/bin/flake8 .

clean:
	find . -type d -name '__pycache__' -exec rm -rf {} +

