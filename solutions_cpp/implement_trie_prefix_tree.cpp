// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <array>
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
class Trie {
  public:
    std::vector<TrieNode> nodes{1};
    int walk(const std::string& text) const {
        int node = 0;
        for (char character : text) {
            node = nodes[node].children[character - 'a'];
            if (node == -1)
                return -1;
        }
        return node;
    }
    void insert(const std::string& word) {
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
    bool search(const std::string& word) const {
        int node = walk(word);
        return node != -1 && nodes[node].terminal;
    }
    bool startsWith(const std::string& prefix) const {
        return walk(prefix) != -1;
    }
};
