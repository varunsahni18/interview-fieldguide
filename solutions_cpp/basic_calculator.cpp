// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <string>
#include <utility>
#include <vector>

class Solution {
  public:
    int calculate(const std::string& text) {
        long long result = 0, number = 0;
        int sign = 1;
        std::vector<std::pair<long long, int>> contexts;
        for (char character : text) {
            if (character >= '0' && character <= '9')
                number = number * 10 + character - '0';
            else if (character == '+' || character == '-') {
                result += sign * number;
                number = 0;
                sign = character == '+' ? 1 : -1;
            } else if (character == '(') {
                contexts.emplace_back(result, sign);
                result = number = 0;
                sign = 1;
            } else if (character == ')') {
                result += sign * number;
                auto [outer_result, outer_sign] = contexts.back();
                contexts.pop_back();
                result = outer_result + outer_sign * result;
                number = 0;
                sign = 1;
            }
        }
        return static_cast<int>(result + sign * number);
    }
};
