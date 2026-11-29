#include <algorithm>
#include <limits>
#include <stdexcept>
#include <vector>

class Solution {
  public:
    double findMedianSortedArrays(const std::vector<int>& first, const std::vector<int>& second) {
        if (first.size() > second.size())
            return findMedianSortedArrays(second, first);
        const int m = static_cast<int>(first.size()), n = static_cast<int>(second.size()),
                  left_size = (m + n + 1) / 2;
        int left = 0, right = m;
        while (left <= right) {
            const int i = left + (right - left) / 2, j = left_size - i;
            const long long al = i ? first[i - 1] : std::numeric_limits<long long>::lowest();
            const long long ar = i < m ? first[i] : std::numeric_limits<long long>::max();
            const long long bl = j ? second[j - 1] : std::numeric_limits<long long>::lowest();
            const long long br = j < n ? second[j] : std::numeric_limits<long long>::max();
            if (al > br)
                right = i - 1;
            else if (bl > ar)
                left = i + 1;
            else if ((m + n) % 2)
                return static_cast<double>(std::max(al, bl));
            else
                return (static_cast<double>(std::max(al, bl)) +
                        static_cast<double>(std::min(ar, br))) /
                       2.0;
        }
        throw std::invalid_argument("Expected sorted inputs with nonempty union");
    }
};
