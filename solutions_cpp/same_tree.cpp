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
    bool isSameTree(TreeNode* first, TreeNode* second) {
        std::vector<std::pair<TreeNode*, TreeNode*>> pending{{first, second}};
        while (!pending.empty()) {
            auto [left, right] = pending.back();
            pending.pop_back();
            if (!left || !right) {
                if (left != right)
                    return false;
                continue;
            }
            if (left->val != right->val)
                return false;
            pending.emplace_back(left->left, right->left);
            pending.emplace_back(left->right, right->right);
        }
        return true;
    }
};
