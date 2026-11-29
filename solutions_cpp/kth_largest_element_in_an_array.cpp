#include <random>
#include <stdexcept>
#include <utility>
#include <vector>

class Solution {
  public:
    // Randomized three-way selection; caller data is preserved.
    int findKthLargest(const std::vector<int>& nums, int k) {
        if (k < 1 || k > static_cast<int>(nums.size())) {
            throw std::invalid_argument("Invalid occurrence rank");
        }
        std::vector<int> values = nums;
        const int target = static_cast<int>(values.size()) - k;
        int left = 0;
        int right = static_cast<int>(values.size()) - 1;
        std::mt19937 generator(std::random_device{}());
        while (left <= right) {
            const int pivot = values[std::uniform_int_distribution<int>(left, right)(generator)];
            int smaller = left;
            int current = left;
            int larger = right;
            while (current <= larger) {
                if (values[current] < pivot) {
                    std::swap(values[smaller], values[current]);
                    ++smaller;
                    ++current;
                } else if (values[current] > pivot) {
                    std::swap(values[current], values[larger]);
                    --larger;
                } else {
                    ++current;
                }
            }
            if (target < smaller) {
                right = smaller - 1;
            } else if (target > larger) {
                left = larger + 1;
            } else {
                return values[target];
            }
        }
        throw std::logic_error("Selection invariant violated");
    }
};
