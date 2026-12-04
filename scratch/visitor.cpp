#include <iostream>

class Swap;
class Swaption;

class InstrumentVisitor {
public:
    virtual ~InstrumentVisitor() = default;
    virtual void visit(const Swap&) = 0;
    virtual void visit(const Swaption&) = 0;
};

class Instrument {
public:
    virtual void accept(InstrumentVisitor&) = 0;
};

class Swap : public Instrument {
    double rate_ = 0;
public:
    Swap(double rate) : rate_(rate) {}
    double GetRate() const { return rate_; }
    void accept(InstrumentVisitor& v) override { v.visit(*this); };
};

class Swaption : public Instrument {
    double strike_ = 0;
public:
    Swaption(double strike) : strike_(strike) {}
    double GetStrike() const { return strike_; }
    void accept(InstrumentVisitor& v) override { v.visit(*this); };
};

class SummaryVisitor : public InstrumentVisitor {
    void visit(const Swaption& swaption) override {
        std::cout << "Swaption with strike: " << swaption.GetStrike() << "\n";
    }
    void visit(const Swap& swap) override {
        std::cout << "Swap with strike: " << swap.GetRate() << "\n";
    }
};

int main() {
    Swap swap(0.03);
    Swaption swaption(0.035);
    SummaryVisitor report;

    swap.accept(report);
    swaption.accept(report);
}