venv:
	python3 -m venv venv
	./venv/bin/pip install -r requirements.txt

setup: 
	./venv/bin/pup install -r requirements.txt

run: venv
	./venv/bin/python jobVisualizer.py
