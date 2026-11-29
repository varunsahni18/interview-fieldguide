#include <vector>

// Store old and next states in different bits until every cell has been evaluated.
class Solution {
  public:
    void gameOfLife(std::vector<std::vector<int>>& board) {
        if (board.empty() || board.front().empty())
            return;
        int rows = static_cast<int>(board.size()), columns = static_cast<int>(board.front().size());
        for (int row = 0; row < rows; ++row)
            for (int column = 0; column < columns; ++column) {
                int live_neighbors = 0;
                for (int dr = -1; dr <= 1; ++dr)
                    for (int dc = -1; dc <= 1; ++dc) {
                        if (dr == 0 && dc == 0)
                            continue;
                        int nr = row + dr, nc = column + dc;
                        if (nr >= 0 && nr < rows && nc >= 0 && nc < columns)
                            live_neighbors += board[nr][nc] & 1;
                    }
                if (live_neighbors == 3 || ((board[row][column] & 1) && live_neighbors == 2))
                    board[row][column] |= 2;
            }
        for (auto& row : board)
            for (auto& value : row)
                value >>= 1;
    }
};
