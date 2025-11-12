.PHONY: run

run:
	@zig build-exe main.zig -target wasm32-freestanding -fno-entry --export=wc_count
	@uv run main.py

test:
	@uv run main-lafarge.py

install:
	@uv sync
