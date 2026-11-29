// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* reverseBetween(ListNode* head, int left, int right) {
        ListNode sentinel(0, head);
        auto before = &sentinel;
        for (int index = 1; index < left; ++index)
            before = before->next;
        auto segment_tail = before->next;
        for (int index = left; index < right; ++index) {
            auto moved = segment_tail->next;
            segment_tail->next = moved->next;
            moved->next = before->next;
            before->next = moved;
        }
        return sentinel.next;
    }
};
