#include <iostream>

class Integrator {
public:
    virtual ~Integrator() = default;
    virtual double Compute(double, double) const = 0;
};

class LeftRule : public Integrator {
public:
    double Compute(double fa, double fb) const override { return fa; }
};

class TrapRule : public Integrator {
public:
    double Compute(double fa, double fb) const override { return 0.5*(fa + fb); }
};

double Integrate(const Integrator& method) {
    return method.Compute(1, 2);
}

int main() {
    LeftRule left;
    TrapRule trap;

    std::cout << Integrate(left) << "\n";
    std::cout << Integrate(trap) << "\n";
}
