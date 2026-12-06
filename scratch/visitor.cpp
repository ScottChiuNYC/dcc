#include <iostream>

class Swap;
class Swaption;

class InstrumentVisitor {
public:
    virtual ~InstrumentVisitor() = default;
    virtual void Visit(const Swap&) = 0;
    virtual void Visit(const Swaption&) = 0;
};

class Instrument {
public:
    virtual ~Instrument() = default;
    virtual void Accept(InstrumentVisitor&) const = 0;
};

class Swap : public Instrument {
    double rate_ = 0;
public:
    explicit Swap(double rate) : rate_(rate) {}
    double GetRate() const { return rate_; }
    void Accept(InstrumentVisitor& v) const override { v.Visit(*this); }
};

class Swaption : public Instrument {
    double strike_ = 0;
public:
    explicit Swaption(double strike) : strike_(strike) {}
    double GetStrike() const { return strike_; }
    void Accept(InstrumentVisitor& v) const override { v.Visit(*this); }
};

class SummaryVisitor : public InstrumentVisitor {
public:
    void Visit(const Swap& swap) override {
        std::cout << "Swap with rate " << swap.GetRate() << "\n";
    }
    void Visit(const Swaption& swaption) override {
        std::cout << "Swaption with strike " << swaption.GetStrike() << "\n";
    }
};

int main() {
    Swap swap(0.03);
    Swaption swaption(0.035);
    SummaryVisitor report;

    swap.Accept(report);
    swaption.Accept(report);
}