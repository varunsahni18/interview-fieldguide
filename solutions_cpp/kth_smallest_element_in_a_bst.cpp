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

class Solution {
  public:
    int kthSmallest(TreeNode* root, int k) {
        std::vector<TreeNode*> ancestors;
        while (root || !ancestors.empty()) {
            while (root) {
                ancestors.push_back(root);
                root = root->left;
            }
            root = ancestors.back();
            ancestors.pop_back();
            if (--k == 0)
                return root->val;
            root = root->right;
        }
        throw std::invalid_argument("invalid rank");
    }
};
