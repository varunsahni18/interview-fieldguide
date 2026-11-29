#include <sstream>
#include <string>
#include <unordered_map>

// Apply the same two-way mapping rule to pattern symbols and whole words.
class Solution {
  public:
    bool wordPattern(const std::string& pattern, const std::string& s) {
        std::istringstream input(s);
        std::unordered_map<char, std::string> symbol_to_word;
        std::unordered_map<std::string, char> word_to_symbol;
        std::string word;
        for (char symbol : pattern) {
            if (!(input >> word))
                return false;
            if ((symbol_to_word.count(symbol) && symbol_to_word[symbol] != word) ||
                (word_to_symbol.count(word) && word_to_symbol[word] != symbol))
                return false;
            symbol_to_word[symbol] = word;
            word_to_symbol[word] = symbol;
        }
        return !(input >> word);
    }
};
