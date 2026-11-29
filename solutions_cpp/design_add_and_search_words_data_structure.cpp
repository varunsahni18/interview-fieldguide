// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <array>
#include <string>
#include <utility>
#include <vector>

struct TrieNode {
    std::array<int, 26> children;
    bool terminal = false;
    long long count = 0;
    TrieNode() {
        children.fill(-1);
    }
};
class WordDictionary {
  public:
    std::vector<TrieNode> nodes{1};
    void addWord(const std::string& word) {
        int node = 0;
        for (char character : word) {
            int letter = character - 'a';
            if (nodes[node].children[letter] == -1) {
                int child = static_cast<int>(nodes.size());
                nodes[node].children[letter] = child;
                nodes.emplace_back();
            }
            node = nodes[node].children[letter];
        }
        nodes[node].terminal = true;
    }
    bool search(const std::string& pattern) const {
        std::vector<int> frontier{0};
        for (char character : pattern) {
            std::vector<int> following;
            for (int node : frontier) {
                if (character == '.') {
                    for (int child : nodes[node].children)
                        if (child != -1)
                            following.push_back(child);
                } else {
                    int child = nodes[node].children[character - 'a'];
                    if (child != -1)
                        following.push_back(child);
                }
            }
            frontier = std::move(following);
            if (frontier.empty())
                return false;
        }
        return std::any_of(frontier.begin(), frontier.end(),
                           [&](int node) { return nodes[node].terminal; });
    }
};
