#include <iostream>

class Integrator {
public:
    virtual ~Integrator() = default;
    virtual double Compute(double, double) const = 0;
};

class Left : public Integrator {
public:
    double Compute(double fa, double fb) const override { return fa; }
};

class Trapezoidal : public Integrator {
public:
    double Compute(double fa, double fb) const override { return 0.5*(fa + fb); }
};

double ComputeIntegral(const Integrator& method) {
    return method.Compute(1, 2);
}

int main() {
    Left left;
    Trapezoidal trap;

    std::cout << ComputeIntegral(left) << "\n";
    std::cout << ComputeIntegral(trap) << "\n";
}
