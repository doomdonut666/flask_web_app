venv:
	python3 -m venv .venv

install:
	pip install -r requirements

run:
	python app.py
