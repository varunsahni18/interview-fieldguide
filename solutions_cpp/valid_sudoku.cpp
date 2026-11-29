#include <array>
#include <vector>

// Rows, columns and boxes each maintain their own set of seen digits.
class Solution {
  public:
    bool isValidSudoku(std::vector<std::vector<char>>& board) {
        std::array<int, 9> rows{}, columns{}, boxes{};
        for (int row = 0; row < 9; ++row) {
            for (int column = 0; column < 9; ++column) {
                char digit = board[row][column];
                if (digit == '.')
                    continue;
                int bit = 1 << (digit - '1');
                int box = row / 3 * 3 + column / 3;
                if ((rows[row] & bit) || (columns[column] & bit) || (boxes[box] & bit))
                    return false;
                rows[row] |= bit;
                columns[column] |= bit;
                boxes[box] |= bit;
            }
        }
        return true;
    }
};
