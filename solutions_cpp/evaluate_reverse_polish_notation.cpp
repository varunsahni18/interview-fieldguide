// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <string>
#include <vector>

class Solution {
  public:
    int evalRPN(std::vector<std::string>& tokens) {
        std::vector<long long> values;
        for (const auto& token : tokens) {
            bool operation = token == "+" || token == "-" || token == "*" || token == "/";
            if (!operation) {
                values.push_back(std::stoll(token));
                continue;
            }
            long long right = values.back();
            values.pop_back();
            long long left = values.back();
            values.pop_back();
            long long value = token == "+"   ? left + right
                              : token == "-" ? left - right
                              : token == "*" ? left * right
                                             : left / right;
            values.push_back(value);
        }
        return static_cast<int>(values.back());
    }
};
