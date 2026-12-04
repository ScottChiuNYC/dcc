poetry install
poetry run pytest tests/python
poetry run python -c "from dcc.dcc_core import Point; print(Point(0.0, 0.0).GetCoordinates())"