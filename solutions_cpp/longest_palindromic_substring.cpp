#include <algorithm>
#include <string>
#include <vector>

class Solution {
  public:
    std::string longestPalindrome(const std::string& s) {
        int bestStart = 0;
        int bestLength = 0;

        const int size = static_cast<int>(s.size());
        std::vector<int> odd(size, 0);
        int left = 0;
        int right = -1;
        for (int center = 0; center < size; ++center) {
            int radius =
                center > right ? 1 : std::min(odd[left + right - center], right - center + 1);
            while (center - radius >= 0 && center + radius < size &&
                   s[center - radius] == s[center + radius]) {
                ++radius;
            }
            odd[center] = radius;
            if (2 * radius - 1 > bestLength) {
                bestStart = center - radius + 1;
                bestLength = 2 * radius - 1;
            }
            if (center + radius - 1 > right) {
                left = center - radius + 1;
                right = center + radius - 1;
            }
        }
        std::vector<int> even(size, 0);
        left = 0;
        right = -1;
        for (int center = 0; center < size; ++center) {
            int radius =
                center > right ? 0 : std::min(even[left + right - center + 1], right - center + 1);
            while (center - radius - 1 >= 0 && center + radius < size &&
                   s[center - radius - 1] == s[center + radius]) {
                ++radius;
            }
            even[center] = radius;
            if (2 * radius > bestLength) {
                bestStart = center - radius;
                bestLength = 2 * radius;
            }
            if (center + radius - 1 > right) {
                left = center - radius;
                right = center + radius - 1;
            }
        }
        return s.substr(bestStart, bestLength);
    }
};
