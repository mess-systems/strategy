PYTHON ?= python3

.PHONY: check verify

check:
	$(PYTHON) scripts/validate.py --public examples/northstar-logistics

verify:
	$(PYTHON) -m unittest discover -s tests -v
