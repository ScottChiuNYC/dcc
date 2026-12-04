#pragma once

#include <unordered_map>
#include <string>
#include <string_view>

std::unordered_map<char, int> Counter(std::string_view s);