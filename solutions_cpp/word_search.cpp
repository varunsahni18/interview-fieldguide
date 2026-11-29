#include <algorithm>
#include <array>
#include <cstddef>
#include <functional>
#include <string>
#include <vector>

class Solution {
  public:
    bool exist(const std::vector<std::vector<char>>& board, std::string word) {
        if (word.empty())
            return true;
        if (board.empty() || board[0].empty())
            return false;
        const int rows = static_cast<int>(board.size()), cols = static_cast<int>(board[0].size());
        std::array<int, 256> counts{};
        for (const auto& row : board)
            for (unsigned char letter : row)
                ++counts[letter];
        auto needed = counts;
        for (unsigned char letter : word)
            if (--needed[letter] < 0)
                return false;
        if (counts[static_cast<unsigned char>(word.front())] >
            counts[static_cast<unsigned char>(word.back())])
            std::reverse(word.begin(), word.end());
        std::vector<std::vector<bool>> visited(rows, std::vector<bool>(cols, false));
        std::function<bool(int, int, std::size_t)> search = [&](int row, int col,
                                                                std::size_t index) {
            if (row < 0 || row >= rows || col < 0 || col >= cols || visited[row][col] ||
                board[row][col] != word[index])
                return false;
            if (index + 1 == word.size())
                return true;
            visited[row][col] = true;
            const bool found = search(row + 1, col, index + 1) || search(row - 1, col, index + 1) ||
                               search(row, col + 1, index + 1) || search(row, col - 1, index + 1);
            visited[row][col] = false;
            return found;
        };
        for (int row = 0; row < rows; ++row)
            for (int col = 0; col < cols; ++col)
                if (search(row, col, 0))
                    return true;
        return false;
    }
};
