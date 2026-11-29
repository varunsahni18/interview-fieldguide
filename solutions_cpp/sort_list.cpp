#include <cstddef>

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
    static ListNode* split(ListNode* start, std::size_t size) {
        if (!start)
            return nullptr;
        for (std::size_t index = 1; index < size && start->next; ++index)
            start = start->next;
        auto* following = start->next;
        start->next = nullptr;
        return following;
    }

  public:
    ListNode* sortList(ListNode* head) {
        std::size_t length = 0;
        for (auto* cursor = head; cursor; cursor = cursor->next)
            ++length;
        ListNode dummy(0, head);
        for (std::size_t width = 1; width < length; width *= 2) {
            auto* tail = &dummy;
            auto* current = dummy.next;
            while (current) {
                auto* left = current;
                auto* right = split(left, width);
                current = split(right, width);
                while (left && right) {
                    if (left->val <= right->val) {
                        tail->next = left;
                        left = left->next;
                    } else {
                        tail->next = right;
                        right = right->next;
                    }
                    tail = tail->next;
                }
                tail->next = left ? left : right;
                while (tail->next)
                    tail = tail->next;
            }
            if (width > length / 2)
                break;
        }
        return dummy.next;
    }
};
