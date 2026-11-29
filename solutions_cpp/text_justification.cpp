#include <cstddef>
#include <string>
#include <utility>
#include <vector>

// Choose each line’s words greedily, then distribute its spaces with quotient and remainder.
class Solution {
  public:
    std::vector<std::string> fullJustify(std::vector<std::string>& words, int maxWidth) {
        const auto width = static_cast<std::size_t>(maxWidth);
        std::vector<std::string> lines;
        std::size_t start = 0;
        while (start < words.size()) {
            std::size_t end = start, letters = 0;
            while (end < words.size() && letters + words[end].size() + end - start <= width)
                letters += words[end++].size();
            const auto count = end - start;
            std::string line;
            line.reserve(width);
            if (count == 1 || end == words.size()) {
                for (auto index = start; index < end; ++index) {
                    if (index > start)
                        line += ' ';
                    line += words[index];
                }
                line.append(width - line.size(), ' ');
            } else {
                const auto base = (width - letters) / (count - 1),
                           extra = (width - letters) % (count - 1);
                for (std::size_t offset = 0; offset < count; ++offset) {
                    line += words[start + offset];
                    if (offset + 1 < count)
                        line.append(base + (offset < extra), ' ');
                }
            }
            lines.push_back(std::move(line));
            start = end;
        }
        return lines;
    }
};
