// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct ListNode {
    int val;
    ListNode* next;
    explicit ListNode(int value = 0, ListNode* following = nullptr) : val(value), next(following) {}
};

class Solution {
  public:
    ListNode* deleteDuplicates(ListNode* head) {
        ListNode sentinel(0, head);
        auto before = &sentinel;
        auto current = head;
        while (current) {
            if (current->next && current->val == current->next->val) {
                int repeated = current->val;
                while (current && current->val == repeated)
                    current = current->next;
                before->next = current;
            } else {
                before = current;
                current = current->next;
            }
        }
        return sentinel.next;
    }
};
