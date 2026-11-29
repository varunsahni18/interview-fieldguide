// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* addTwoNumbers(ListNode* first, ListNode* second) {
        ListNode sentinel;
        auto tail = &sentinel;
        int carry = 0;
        while (first || second || carry) {
            int total = carry;
            if (first) {
                total += first->val;
                first = first->next;
            }
            if (second) {
                total += second->val;
                second = second->next;
            }
            carry = total / 10;
            tail->next = new ListNode(total % 10);
            tail = tail->next;
        }
        return sentinel.next;
    }
};
