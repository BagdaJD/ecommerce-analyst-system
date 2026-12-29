# ecommerce-analyst-system
A system that generates reports based on input data, providing a summary of profitability, revenue, expenses, etc.

In the future, it can be expanded for further analytics and include data visualization.


# Initializing
uv init
uv add --dev pyright pytest ruff
uv sync --locked
uv sync

# Ruff Linter
uv run ruff check .
uv run ruff check --fix
uv run ruff format --check .
uv run ruff format .


# Type checking and tests
uv run pyright
uv run pytest