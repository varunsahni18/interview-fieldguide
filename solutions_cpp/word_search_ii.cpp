// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <array>
#include <cstddef>
#include <functional>
#include <string>
#include <vector>

struct TrieNode {
    std::array<int, 26> children;
    bool terminal = false;
    long long count = 0;
    TrieNode() {
        children.fill(-1);
    }
};
class Solution {
  public:
    std::vector<std::string> findWords(std::vector<std::vector<char>>& board,
                                       std::vector<std::string>& words) {
        if (board.empty() || board[0].empty())
            return {};
        std::vector<TrieNode> trie(1);
        std::vector<int> word_index(1, -1);
        for (std::size_t index = 0; index < words.size(); ++index) {
            int node = 0;
            for (char character : words[index]) {
                int letter = character - 'a';
                if (trie[node].children[letter] == -1) {
                    int child = static_cast<int>(trie.size());
                    trie[node].children[letter] = child;
                    trie.emplace_back();
                    word_index.push_back(-1);
                }
                node = trie[node].children[letter];
            }
            word_index[node] = static_cast<int>(index);
        }
        int rows = static_cast<int>(board.size()), columns = static_cast<int>(board[0].size());
        const int directions[5] = {1, 0, -1, 0, 1};
        std::vector<std::string> found;
        std::function<void(int, int, int)> search = [&](int row, int column, int parent) {
            char character = board[row][column];
            if (character == '#')
                return;
            int node = trie[parent].children[character - 'a'];
            if (node == -1)
                return;
            if (word_index[node] != -1) {
                found.push_back(words[word_index[node]]);
                word_index[node] = -1;
            }
            board[row][column] = '#';
            for (int direction = 0; direction < 4; ++direction) {
                int nr = row + directions[direction], nc = column + directions[direction + 1];
                if (nr >= 0 && nr < rows && nc >= 0 && nc < columns)
                    search(nr, nc, node);
            }
            board[row][column] = character;
            if (word_index[node] == -1 &&
                std::all_of(trie[node].children.begin(), trie[node].children.end(),
                            [](int child) { return child == -1; }))
                trie[parent].children[character - 'a'] = -1;
        };
        for (int row = 0; row < rows; ++row)
            for (int column = 0; column < columns; ++column)
                search(row, column, 0);
        return found;
    }
};
