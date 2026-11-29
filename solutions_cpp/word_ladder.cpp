// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>

class Solution {
  public:
    int ladderLength(std::string beginWord, std::string endWord,
                     std::vector<std::string>& wordList) {
        if (beginWord == endWord)
            return 1;
        std::unordered_set<std::string> unused(wordList.begin(), wordList.end());
        if (!unused.count(endWord))
            return 0;
        std::unordered_set<std::string> front{beginWord}, back{endWord};
        unused.erase(beginWord);
        unused.erase(endWord);
        int length = 1;
        while (!front.empty() && !back.empty()) {
            if (front.size() > back.size())
                front.swap(back);
            std::unordered_set<std::string> following;
            for (const auto& word : front) {
                for (std::size_t index = 0; index < word.size(); ++index) {
                    for (char character = 'a'; character <= 'z'; ++character) {
                        if (character == word[index])
                            continue;
                        auto candidate = word;
                        candidate[index] = character;
                        if (back.count(candidate))
                            return length + 1;
                        if (unused.erase(candidate))
                            following.insert(std::move(candidate));
                    }
                }
            }
            front = std::move(following);
            ++length;
        }
        return 0;
    }
};
