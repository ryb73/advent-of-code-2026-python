check:
	uv run pyrefly check
	uv run ruff check

watch:
	watchexec -e py -- make check

.PHONY: check watch
