// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <stdexcept>

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* reverseKGroup(ListNode* head, int count) {
        if (count < 1)
            throw std::invalid_argument("group size must be positive");
        ListNode sentinel(0, head);
        auto before = &sentinel;
        while (true) {
            auto last = before;
            for (int index = 0; index < count; ++index) {
                last = last->next;
                if (!last)
                    return sentinel.next;
            }
            auto after = last->next;
            auto previous = after;
            auto current = before->next;
            while (current != after) {
                auto following = current->next;
                current->next = previous;
                previous = current;
                current = following;
            }
            auto old_head = before->next;
            before->next = last;
            before = old_head;
        }
    }
};
