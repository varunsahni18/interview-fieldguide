#include <cstddef>
#include <vector>

class Solution {
  public:
    std::vector<int> plusOne(std::vector<int>& digits) {
        for (std::size_t index = digits.size(); index > 0; --index) {
            if (digits[index - 1] < 9) {
                ++digits[index - 1];
                return digits;
            }
            digits[index - 1] = 0;
        }
        digits.insert(digits.begin(), 1);
        return digits;
    }
};
