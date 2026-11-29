// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <cstddef>
#include <queue>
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

std::vector<std::vector<int>> tree_levels(TreeNode* root) {
    std::queue<TreeNode*> pending;
    if (root)
        pending.push(root);
    std::vector<std::vector<int>> result;
    while (!pending.empty()) {
        const auto count = pending.size();
        std::vector<int> row;
        for (std::size_t index = 0; index < count; ++index) {
            auto node = pending.front();
            pending.pop();
            row.push_back(node->val);
            if (node->left)
                pending.push(node->left);
            if (node->right)
                pending.push(node->right);
        }
        result.push_back(std::move(row));
    }
    return result;
}
class Solution {
  public:
    std::vector<std::vector<int>> zigzagLevelOrder(TreeNode* root) {
        auto result = tree_levels(root);
        for (std::size_t depth = 1; depth < result.size(); depth += 2)
            std::reverse(result[depth].begin(), result[depth].end());
        return result;
    }
};
