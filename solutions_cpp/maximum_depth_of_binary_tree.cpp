// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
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
    int maxDepth(TreeNode* root) {
        if (!root)
            return 0;
        int maximum = 0;
        std::vector<std::pair<TreeNode*, int>> pending{{root, 1}};
        while (!pending.empty()) {
            auto [node, depth] = pending.back();
            pending.pop_back();
            maximum = std::max(maximum, depth);
            if (node->left)
                pending.emplace_back(node->left, depth + 1);
            if (node->right)
                pending.emplace_back(node->right, depth + 1);
        }
        return maximum;
    }
};
