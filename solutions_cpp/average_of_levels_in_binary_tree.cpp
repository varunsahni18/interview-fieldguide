// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <queue>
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
    std::vector<double> averageOfLevels(TreeNode* root) {
        std::queue<TreeNode*> pending;
        if (root)
            pending.push(root);
        std::vector<double> result;
        while (!pending.empty()) {
            const auto count = pending.size();
            long double total = 0;
            for (std::size_t index = 0; index < count; ++index) {
                auto node = pending.front();
                pending.pop();
                total += node->val;
                if (node->left)
                    pending.push(node->left);
                if (node->right)
                    pending.push(node->right);
            }
            result.push_back(static_cast<double>(total / count));
        }
        return result;
    }
};
