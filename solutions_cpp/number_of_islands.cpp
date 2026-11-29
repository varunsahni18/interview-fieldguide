// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <utility>
#include <vector>

class Solution {
  public:
    int numIslands(std::vector<std::vector<char>>& grid) {
        const int rows = static_cast<int>(grid.size());
        const int columns = rows ? static_cast<int>(grid[0].size()) : 0;
        int islands = 0;
        const int directions[5] = {1, 0, -1, 0, 1};
        for (int row = 0; row < rows; ++row) {
            for (int column = 0; column < columns; ++column) {
                if (grid[row][column] != '1')
                    continue;
                ++islands;
                grid[row][column] = '0';
                std::vector<std::pair<int, int>> pending{{row, column}};
                while (!pending.empty()) {
                    auto [r, c] = pending.back();
                    pending.pop_back();
                    for (int direction = 0; direction < 4; ++direction) {
                        int nr = r + directions[direction], nc = c + directions[direction + 1];
                        if (nr >= 0 && nr < rows && nc >= 0 && nc < columns &&
                            grid[nr][nc] == '1') {
                            grid[nr][nc] = '0';
                            pending.emplace_back(nr, nc);
                        }
                    }
                }
            }
        }
        return islands;
    }
};
