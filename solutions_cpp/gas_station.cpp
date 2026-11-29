#include <cstddef>
#include <cstdint>
#include <vector>

// A failed segment disqualifies every starting point inside it.
class Solution {
  public:
    int canCompleteCircuit(std::vector<int>& gas, std::vector<int>& cost) {
        std::int64_t total = 0, current = 0;
        std::size_t candidate = 0;
        for (std::size_t index = 0; index < gas.size(); ++index) {
            const auto difference = static_cast<std::int64_t>(gas[index]) - cost[index];
            total += difference;
            current += difference;
            if (current < 0) {
                candidate = index + 1;
                current = 0;
            }
        }
        return !gas.empty() && total >= 0 ? static_cast<int>(candidate) : -1;
    }
};
