// C++ version of 

// d = {'A': 'C', 'B': {'E': 'D', 'F': {'G': ['H', 'I', 'J', {'K': 'L', 'M': ['N', 'P', 'Q']}]}}}

// def to_lower(d):
//     if isinstance(d, dict): 
//         return {k.lower(): to_lower(v) for k, v in d.items()}
//     elif isinstance(d, list):
//         return [to_lower(v) for v in d]
//     elif isinstance(d, tuple):
//         return tuple(to_lower(v) for v in d)
//     elif isinstance(d, str):
//         return d.lower()
//     else:
//         raise ValueError('Unknown type!')

// to_lower(d)  # {'a': 'c', 'b': {'e': 'd', 'f': {'g': ['h', 'i', 'j', {'k': 'l', 'm': ('n', 'p', 'q')}]}}}

#include <unordered_map>
#include <iostream>
#include <optional>
#include <string>

class JSON {
    std::optional<char> char_;
    std::optional<std::vector<JSON>> list_;
    std::optional<std::unordered_map<std::string, JSON>> dict_;

public: 
    JSON(char c) : char_(c) {}
    JSON(std::vector<JSON> list) : list_(list) {}
    JSON(std::unordered_map<std::string, JSON> dict) : dict_(dict) {}
    JSON(std::initializer_list<JSON> j) {}

    void Print() const {
        if (char_) {
            std::cout << char_.value() << ", ";
        } else if (list_) {
            std::cout << '['; 
            for (const auto& j : list_.value()) {
                j.Print();
                std::cout << ", "; 
            }
            std::cout << ']'; 
        } else {  // dict_ has value
            std::cout << '{'; 
            for (const auto& [k, v] : dict_.value()) {
                std::cout << k << ": "; 
                v.Print();
                std::cout << ", "; 
            }
            std::cout << '}'; 
        }
    }
};

int main() {
    // JSON j = {{'A', 'C'}, {'B', {{'E', 'D'}, {'F', {{'G', {'H', 'I', 'J', {{'K', 'L'}, {'M', {'N', 'P', 'Q'}}}}}}}}}};
    // JSON j = {JSON('A'), JSON('B'), JSON('C')};
    // j.Print();

    // std::unordered_map<char, char> j = {{'A', 'B'}, {'C', 'D'}}; 
    return 0;
}