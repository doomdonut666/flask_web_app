venv:
	python3 -m venv .venv

activate-venv:
	source .venv/bin/activate

run:
	python app.py

install:
	pip install -r requirements
