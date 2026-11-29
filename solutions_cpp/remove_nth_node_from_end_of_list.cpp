// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* removeNthFromEnd(ListNode* head, int count) {
        ListNode sentinel(0, head);
        auto slow = &sentinel;
        auto fast = &sentinel;
        for (int index = 0; index < count; ++index)
            fast = fast->next;
        while (fast->next) {
            slow = slow->next;
            fast = fast->next;
        }
        auto removed = slow->next;
        slow->next = removed->next;
        removed->next = nullptr;
        return sentinel.next;
    }
};
