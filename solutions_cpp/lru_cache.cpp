#include <iterator>
// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <list>
#include <stdexcept>
#include <unordered_map>
#include <utility>

class LRUCache {
  protected:
    using Entries = std::list<std::pair<int, int>>;
    std::size_t capacity_;
    Entries entries_;
    std::unordered_map<int, Entries::iterator> positions_;
    void evict_to_capacity() {
        while (entries_.size() > capacity_) {
            positions_.erase(entries_.front().first);
            entries_.pop_front();
        }
    }

  public:
    explicit LRUCache(int capacity) {
        if (capacity < 0)
            throw std::invalid_argument("negative capacity");
        capacity_ = static_cast<std::size_t>(capacity);
    }
    LRUCache(const LRUCache&) = delete;
    LRUCache& operator=(const LRUCache&) = delete;
    int get(int key) {
        auto found = positions_.find(key);
        if (found == positions_.end())
            return -1;
        entries_.splice(entries_.end(), entries_, found->second);
        return found->second->second;
    }
    void put(int key, int value) {
        auto found = positions_.find(key);
        if (found != positions_.end()) {
            found->second->second = value;
            entries_.splice(entries_.end(), entries_, found->second);
        } else {
            entries_.emplace_back(key, value);
            positions_[key] = std::prev(entries_.end());
        }
        evict_to_capacity();
    }
};
