.PHONY: test render c-render verify

PYTHON ?= python3
CC ?= cc

test:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -v

render:
	PYTHONPATH=src $(PYTHON) -m indras_pearls --depth 6 --output assets/indra-pearls.svg

build/indra-pearls: c/indra_pearls.c
	mkdir -p build
	$(CC) -std=c11 -O3 -Wall -Wextra -Wpedantic $< -lm -o $@

c-render: build/indra-pearls
	./build/indra-pearls --depth 6 --output build/indra-pearls-c.svg

verify: test render c-render
