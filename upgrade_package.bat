poetry install
poetry run pytest
poetry run python -c "from dcc import hello; print(hello())"