# ecommerce-analyst-system

#Инициализация проекта + зависимости
uv init
uv add --dev pyright pytest ruff

##Линтер
uv run ruff check .
uv run ruff check -fix


#Типизация и тесты
uv run pyright
uv run pytest