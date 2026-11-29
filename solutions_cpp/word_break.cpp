#include <algorithm>
#include <cstddef>
#include <map>
#include <string>
#include <vector>

class Solution {
    struct TrieNode {
        std::map<char, std::size_t> next;
        bool terminal = false;
    };

  public:
    bool wordBreak(const std::string& s, const std::vector<std::string>& wordDict) {
        std::vector<TrieNode> trie(1);
        std::size_t longest = 0;
        for (const auto& word : wordDict) {
            std::size_t node = 0;
            longest = std::max(longest, word.size());
            for (char character : word) {
                auto found = trie[node].next.find(character);
                if (found == trie[node].next.end()) {
                    const auto child = trie.size();
                    trie[node].next.emplace(character, child);
                    trie.emplace_back();
                    node = child;
                } else {
                    node = found->second;
                }
            }
            trie[node].terminal = true;
        }
        std::vector<bool> reachable(s.size() + 1, false);
        reachable[0] = true;
        for (std::size_t start = 0; start < s.size(); ++start) {
            if (!reachable[start]) {
                continue;
            }
            std::size_t node = 0;
            for (std::size_t end = start; end < s.size() && end - start < longest; ++end) {
                const auto found = trie[node].next.find(s[end]);
                if (found == trie[node].next.end()) {
                    break;
                }
                node = found->second;
                if (trie[node].terminal) {
                    reachable[end + 1] = true;
                }
            }
            if (reachable.back()) {
                return true;
            }
        }
        return reachable.back();
    }
};
