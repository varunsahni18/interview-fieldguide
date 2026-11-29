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
    bool hasPathSum(TreeNode* root, int target) {
        std::vector<std::pair<TreeNode*, long long>> pending;
        if (root)
            pending.emplace_back(root, root->val);
        while (!pending.empty()) {
            auto [node, total] = pending.back();
            pending.pop_back();
            if (!node->left && !node->right && total == target)
                return true;
            if (node->left)
                pending.emplace_back(node->left, total + node->left->val);
            if (node->right)
                pending.emplace_back(node->right, total + node->right->val);
        }
        return false;
    }
};
