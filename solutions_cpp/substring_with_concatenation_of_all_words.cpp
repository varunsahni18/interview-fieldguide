#include <string>
#include <unordered_map>
#include <vector>

// Equal word lengths let each offset become an independent token stream.
class Solution {
  public:
    std::vector<int> findSubstring(const std::string& s, std::vector<std::string>& words) {
        if (words.empty() || words.front().empty())
            return {};
        const int word_width = static_cast<int>(words.front().size());
        const int word_count = static_cast<int>(words.size());
        std::unordered_map<std::string, int> required;
        for (const auto& word : words)
            ++required[word];
        std::vector<int> answers;
        if (words.size() > s.size() / word_width)
            return answers;
        for (int offset = 0; offset < word_width; ++offset) {
            int left = offset;
            int used = 0;
            std::unordered_map<std::string, int> counts;
            for (int right = offset; right + word_width <= static_cast<int>(s.size());
                 right += word_width) {
                std::string token = s.substr(right, word_width);
                if (!required.count(token)) {
                    counts.clear();
                    used = 0;
                    left = right + word_width;
                    continue;
                }
                ++counts[token];
                ++used;
                while (counts[token] > required[token]) {
                    --counts[s.substr(left, word_width)];
                    left += word_width;
                    --used;
                }
                if (used == word_count)
                    answers.push_back(left);
            }
        }
        return answers;
    }
};
