// C++17. Returned raw tree/list/graph nodes are owned by the caller.

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    explicit TreeNode(int value = 0, TreeNode* left_child = nullptr,
                      TreeNode* right_child = nullptr)
        : val(value), left(left_child), right(right_child) {}
};

class Solution {
  public:
    void flatten(TreeNode* root) {
        for (auto current = root; current; current = current->right) {
            if (!current->left)
                continue;
            auto predecessor = current->left;
            while (predecessor->right)
                predecessor = predecessor->right;
            predecessor->right = current->right;
            current->right = current->left;
            current->left = nullptr;
        }
    }
};
