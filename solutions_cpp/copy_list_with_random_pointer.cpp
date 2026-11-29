// C++17. Returned raw tree/list/graph nodes are owned by the caller.

class Node {
  public:
    int val;
    Node* next;
    Node* random;
    explicit Node(int value, Node* following = nullptr, Node* random_target = nullptr)
        : val(value), next(following), random(random_target) {}
};

class Solution {
  public:
    Node* copyRandomList(Node* head) {
        for (auto current = head; current; current = current->next->next)
            current->next = new Node(current->val, current->next);
        for (auto current = head; current; current = current->next->next)
            current->next->random = current->random ? current->random->next : nullptr;
        Node sentinel(0);
        auto tail = &sentinel;
        auto current = head;
        while (current) {
            auto clone = current->next;
            current->next = clone->next;
            tail->next = clone;
            tail = clone;
            current = current->next;
        }
        tail->next = nullptr;
        return sentinel.next;
    }
};
