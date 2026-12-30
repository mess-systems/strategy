PYTHON ?= python3

.PHONY: check verify

check:
	$(PYTHON) -m unittest discover -s tests -v

verify: check
	$(PYTHON) scripts/scan_public.py
