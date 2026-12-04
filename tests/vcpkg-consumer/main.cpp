#include "dcc_core/point.h"

int main() {
    Point p(3.0, 4.0);
    const auto [x, y] = p.GetCoordinates();
    return (x == 3.0 && y == 4.0) ? 0 : 1;
}
