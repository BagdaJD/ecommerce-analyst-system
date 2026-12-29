# ecommerce-analyst-system
Система, котрая выдает отчет по полученным данным, изображая некуоторую сводку по прибыльности, доходам, расходам и т.д

В дальнейшем, можно будет использовать для аналитики и добавить визуализацию.


#Initializing
uv init
uv add --dev pyright pytest ruff
uv sync --locked
uv sync

#Ruff Linter
uv run ruff check .
uv run ruff check -fix
uv run ruff format --check .
uv run ruff format .


#Typing with tests
uv run pyright
uv run pytest