// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <utility>
#include <vector>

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
    TreeNode* invertTree(TreeNode* root) {
        std::vector<TreeNode*> pending;
        if (root)
            pending.push_back(root);
        while (!pending.empty()) {
            auto node = pending.back();
            pending.pop_back();
            std::swap(node->left, node->right);
            if (node->left)
                pending.push_back(node->left);
            if (node->right)
                pending.push_back(node->right);
        }
        return root;
    }
};
