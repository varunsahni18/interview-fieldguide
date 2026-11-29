// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <optional>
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
    bool isValidBST(TreeNode* root) {
        std::vector<TreeNode*> ancestors;
        std::optional<int> previous;
        while (root || !ancestors.empty()) {
            while (root) {
                ancestors.push_back(root);
                root = root->left;
            }
            root = ancestors.back();
            ancestors.pop_back();
            if (previous && root->val <= *previous)
                return false;
            previous = root->val;
            root = root->right;
        }
        return true;
    }
};
