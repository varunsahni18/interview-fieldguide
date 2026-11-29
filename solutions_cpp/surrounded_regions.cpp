// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <utility>
#include <vector>

class Solution {
  public:
    void solve(std::vector<std::vector<char>>& board) {
        if (board.empty() || board[0].empty())
            return;
        int rows = static_cast<int>(board.size()), columns = static_cast<int>(board[0].size());
        std::vector<std::pair<int, int>> pending;
        auto mark = [&](int row, int column) {
            if (board[row][column] == 'O') {
                board[row][column] = '#';
                pending.emplace_back(row, column);
            }
        };
        for (int row = 0; row < rows; ++row) {
            mark(row, 0);
            mark(row, columns - 1);
        }
        for (int column = 0; column < columns; ++column) {
            mark(0, column);
            mark(rows - 1, column);
        }
        const int directions[5] = {1, 0, -1, 0, 1};
        while (!pending.empty()) {
            auto [row, column] = pending.back();
            pending.pop_back();
            for (int direction = 0; direction < 4; ++direction) {
                int nr = row + directions[direction], nc = column + directions[direction + 1];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < columns)
                    mark(nr, nc);
            }
        }
        for (auto& row : board)
            for (auto& value : row)
                value = value == '#' ? 'O' : 'X';
    }
};
