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
    bool isSymmetric(TreeNode* root) {
        if (!root)
            return true;
        std::vector<std::pair<TreeNode*, TreeNode*>> pending{{root->left, root->right}};
        while (!pending.empty()) {
            auto [left, right] = pending.back();
            pending.pop_back();
            if (!left || !right) {
                if (left != right)
                    return false;
            } else if (left->val != right->val)
                return false;
            else {
                pending.emplace_back(left->left, right->right);
                pending.emplace_back(left->right, right->left);
            }
        }
        return true;
    }
};
