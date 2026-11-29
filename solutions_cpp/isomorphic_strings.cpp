#include <array>
#include <cstddef>
#include <string>

// An isomorphism is a one-to-one mapping, so both directions must agree.
class Solution {
  public:
    bool isIsomorphic(const std::string& s, const std::string& t) {
        if (s.size() != t.size())
            return false;
        std::array<int, 256> forward, backward;
        forward.fill(-1);
        backward.fill(-1);
        for (std::size_t index = 0; index < s.size(); ++index) {
            auto source = static_cast<unsigned char>(s[index]),
                 target = static_cast<unsigned char>(t[index]);
            if ((forward[source] != -1 && forward[source] != target) ||
                (backward[target] != -1 && backward[target] != source))
                return false;
            forward[source] = target;
            backward[target] = source;
        }
        return true;
    }
};
