#include <initializer_list>
// C++17. Returned raw tree/list/graph nodes are owned by the caller.

class Node {
  public:
    int val;
    Node* left;
    Node* right;
    Node* next;
    explicit Node(int value = 0, Node* left_child = nullptr, Node* right_child = nullptr,
                  Node* successor = nullptr)
        : val(value), left(left_child), right(right_child), next(successor) {}
};

class Solution {
  public:
    Node* connect(Node* root) {
        if (root)
            root->next = nullptr;
        auto level = root;
        while (level) {
            Node sentinel;
            auto tail = &sentinel;
            for (auto current = level; current; current = current->next) {
                for (auto child : {current->left, current->right}) {
                    if (child) {
                        tail->next = child;
                        tail = child;
                    }
                }
            }
            tail->next = nullptr;
            level = sentinel.next;
        }
        return root;
    }
};
