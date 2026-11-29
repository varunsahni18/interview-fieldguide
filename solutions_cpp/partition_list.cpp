// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* partition(ListNode* head, int threshold) {
        ListNode less_sentinel, greater_sentinel;
        auto less_tail = &less_sentinel;
        auto greater_tail = &greater_sentinel;
        while (head) {
            auto following = head->next;
            if (head->val < threshold) {
                less_tail->next = head;
                less_tail = head;
            } else {
                greater_tail->next = head;
                greater_tail = head;
            }
            head = following;
        }
        greater_tail->next = nullptr;
        less_tail->next = greater_sentinel.next;
        return less_sentinel.next;
    }
};
