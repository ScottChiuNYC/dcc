#include <iostream>
#include <memory>
#include <string>
#include <stdexcept>

class Model {
public:
    virtual ~Model() = default;
    virtual void Price() const = 0;
};

class HW : public Model {
public:
    void Price() const override { std::cout << "HW pricing\n"; }
};

class Cheyette : public Model {
public:
    void Price() const override { std::cout << "Cheyette pricing\n"; }
};

std::unique_ptr<Model> CreateModel(const std::string& model) {
    if (model == "HW") {
        return std::make_unique<HW>();
    }
    if (model == "Cheyette") {
        return std::make_unique<Cheyette>();
    }
    throw std::invalid_argument("Unknown model!");
}

int main() {
    auto model = CreateModel("Cheyette");
    model->Price();
}