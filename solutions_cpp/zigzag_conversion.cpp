#include <cstddef>
#include <string>
#include <vector>

// Simulate the row of each character, not an entire two-dimensional grid.
class Solution {
  public:
    std::string convert(const std::string& s, int numRows) {
        if (numRows <= 1 || static_cast<std::size_t>(numRows) >= s.size())
            return s;
        std::vector<std::string> rows(static_cast<std::size_t>(numRows));
        int row = 0, direction = 1;
        for (char character : s) {
            rows[row] += character;
            if (row == 0)
                direction = 1;
            else if (row == numRows - 1)
                direction = -1;
            row += direction;
        }
        std::string result;
        result.reserve(s.size());
        for (const auto& characters : rows)
            result += characters;
        return result;
    }
};
