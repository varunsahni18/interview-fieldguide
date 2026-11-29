#include <functional>
#include <queue>
#include <stdexcept>
#include <vector>

class MedianFinder {
    std::priority_queue<int> lower;
    std::priority_queue<int, std::vector<int>, std::greater<int>> upper;

  public:
    void addNum(int num) {
        lower.push(num);
        upper.push(lower.top());
        lower.pop();
        if (upper.size() > lower.size()) {
            lower.push(upper.top());
            upper.pop();
        }
    }
    double findMedian() const {
        if (lower.empty()) {
            throw std::invalid_argument("Median requires at least one value");
        }
        if (lower.size() > upper.size()) {
            return lower.top();
        }
        return (static_cast<double>(lower.top()) + upper.top()) / 2.0;
    }
};
