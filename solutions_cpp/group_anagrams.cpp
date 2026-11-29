#include <array>
#include <cstddef>
#include <map>
#include <string>
#include <vector>

// Use a frequency signature as the dictionary key for an anagram class.
class Solution {
  public:
    std::vector<std::vector<std::string>> groupAnagrams(std::vector<std::string>& strs) {
        std::map<std::array<int, 26>, std::size_t> group_indices;
        std::vector<std::vector<std::string>> groups;
        for (const auto& word : strs) {
            std::array<int, 26> counts{};
            for (char character : word)
                ++counts[character - 'a'];
            auto [position, inserted] = group_indices.emplace(counts, groups.size());
            if (inserted)
                groups.push_back({});
            groups[position->second].push_back(word);
        }
        return groups;
    }
};
