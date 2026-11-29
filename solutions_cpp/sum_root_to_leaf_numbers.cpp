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
    int sumNumbers(TreeNode* root) {
        long long total = 0;
        std::vector<std::pair<TreeNode*, long long>> pending;
        if (root)
            pending.emplace_back(root, root->val);
        while (!pending.empty()) {
            auto [node, number] = pending.back();
            pending.pop_back();
            if (!node->left && !node->right)
                total += number;
            if (node->left)
                pending.emplace_back(node->left, number * 10 + node->left->val);
            if (node->right)
                pending.emplace_back(node->right, number * 10 + node->right->val);
        }
        return static_cast<int>(total);
    }
};
