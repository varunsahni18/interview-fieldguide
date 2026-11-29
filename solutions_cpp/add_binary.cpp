#include <algorithm>
#include <cstddef>
#include <string>

class Solution {
  public:
    std::string addBinary(const std::string& a, const std::string& b) {
        std::size_t first = a.size();
        std::size_t second = b.size();
        int carry = 0;
        std::string bits;
        while (first > 0 || second > 0 || carry != 0) {
            int total = carry;
            if (first > 0) {
                total += a[--first] - '0';
            }
            if (second > 0) {
                total += b[--second] - '0';
            }
            bits.push_back(static_cast<char>('0' + (total & 1)));
            carry = total >> 1;
        }
        std::reverse(bits.begin(), bits.end());
        return bits;
    }
};
