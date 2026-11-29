#include <cstddef>
#include <random>
#include <stdexcept>
#include <unordered_map>
#include <vector>

// A hash table finds values while an array supports uniform random indexing.
class RandomizedSet {
    std::vector<int> values_;
    std::unordered_map<int, std::size_t> positions_;
    std::mt19937 generator_{std::random_device{}()};

  public:
    bool insert(int val) {
        if (positions_.count(val))
            return false;
        positions_.emplace(val, values_.size());
        values_.push_back(val);
        return true;
    }
    bool remove(int val) {
        auto found = positions_.find(val);
        if (found == positions_.end())
            return false;
        const auto removed = found->second;
        int moved = values_.back();
        values_[removed] = moved;
        positions_[moved] = removed;
        values_.pop_back();
        positions_.erase(val);
        return true;
    }
    int getRandom() {
        if (values_.empty())
            throw std::out_of_range("cannot sample an empty set");
        std::uniform_int_distribution<std::size_t> distribution(0, values_.size() - 1);
        return values_[distribution(generator_)];
    }
};
