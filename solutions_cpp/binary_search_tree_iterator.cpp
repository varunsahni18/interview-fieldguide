// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <stdexcept>
#include <vector>

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    explicit TreeNode(int value = 0, TreeNode* left_child = nullptr,
                      TreeNode* right_child = nullptr)
        : val(value), left(left_child), right(right_child) {}
};

class BSTIterator {
    std::vector<TreeNode*> pending_;
    void push_left(TreeNode* node) {
        while (node) {
            pending_.push_back(node);
            node = node->left;
        }
    }

  public:
    explicit BSTIterator(TreeNode* root) {
        push_left(root);
    }
    int next() {
        if (pending_.empty())
            throw std::out_of_range("iterator exhausted");
        auto node = pending_.back();
        pending_.pop_back();
        push_left(node->right);
        return node->val;
    }
    bool hasNext() const {
        return !pending_.empty();
    }
};
