// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* rotateRight(ListNode* head, int shift) {
        if (!head || !head->next)
            return head;
        int length = 1;
        auto tail = head;
        while (tail->next) {
            tail = tail->next;
            ++length;
        }
        int offset = shift % length;
        if (offset < 0)
            offset += length;
        if (offset == 0)
            return head;
        tail->next = head;
        auto new_tail = head;
        for (int index = 0; index < length - offset - 1; ++index)
            new_tail = new_tail->next;
        auto new_head = new_tail->next;
        new_tail->next = nullptr;
        return new_head;
    }
};
