from dcc.dcc_core import Point


def test_point_coordinates():
    assert Point(1.5, -2.0).GetCoordinates() == (1.5, -2.0)
