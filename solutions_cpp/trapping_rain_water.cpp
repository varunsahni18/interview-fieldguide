#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <vector>

// The lower known boundary determines water on its side without knowing the entire other side.
class Solution {
  public:
    int trap(std::vector<int>& height) {
        std::size_t left = 0, right = height.size();
        int left_maximum = 0, right_maximum = 0;
        std::int64_t water = 0;
        while (left < right) {
            if (height[left] <= height[right - 1]) {
                left_maximum = std::max(left_maximum, height[left]);
                water += left_maximum - height[left++];
            } else {
                --right;
                right_maximum = std::max(right_maximum, height[right]);
                water += right_maximum - height[right];
            }
        }
        return static_cast<int>(water);
    }
};
