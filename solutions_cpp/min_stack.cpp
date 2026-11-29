// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <stdexcept>
#include <utility>
#include <vector>

class MinStack {
    std::vector<std::pair<int, int>> entries_;
    void require_value() const {
        if (entries_.empty())
            throw std::out_of_range("stack is empty");
    }

  public:
    void push(int value) {
        int minimum = entries_.empty() ? value : std::min(value, entries_.back().second);
        entries_.emplace_back(value, minimum);
    }
    void pop() {
        require_value();
        entries_.pop_back();
    }
    int top() const {
        require_value();
        return entries_.back().first;
    }
    int getMin() const {
        require_value();
        return entries_.back().second;
    }
};
