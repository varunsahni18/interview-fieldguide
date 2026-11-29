#include <cstddef>
#include <functional>
#include <queue>
#include <tuple>
#include <vector>

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* mergeKLists(const std::vector<ListNode*>& lists) {
        using Entry = std::tuple<int, std::size_t, ListNode*>;
        std::priority_queue<Entry, std::vector<Entry>, std::greater<Entry>> heap;
        std::size_t sequence = 0;
        for (auto* node : lists)
            if (node)
                heap.emplace(node->val, sequence++, node);
        ListNode dummy;
        auto* tail = &dummy;
        while (!heap.empty()) {
            auto* node = std::get<2>(heap.top());
            heap.pop();
            auto* following = node->next;
            tail->next = node;
            tail = node;
            if (following)
                heap.emplace(following->val, sequence++, following);
        }
        tail->next = nullptr;
        return dummy.next;
    }
};
