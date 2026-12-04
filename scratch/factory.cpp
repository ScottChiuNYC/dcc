#include <iostream>
#include <memory>
#include <string>

class Model {
public:
    virtual ~Model() = default;
    virtual void Price() = 0;
};

class Cheyette : public Model {
public: 
    void Price() override { std::cout << "Cheyette pricing\n"; }
};

class HW : public Model {
public: 
    void Price() override { std::cout << "HW pricing\n"; }
};

std::shared_ptr<Model> GetModel(const std::string& model) {
    if (model == "Cheyette") {
        return std::make_shared<Cheyette>();
    }
    if (model == "HW") {
        return std::make_shared<HW>();
    }
}

int main() {
    auto p = GetModel("Cheyette");
    p->Price();
}