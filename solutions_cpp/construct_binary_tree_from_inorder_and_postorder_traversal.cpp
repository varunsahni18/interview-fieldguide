// C++17. Returned raw tree/list/graph nodes are owned by the caller.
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
    TreeNode* buildTree(std::vector<int>& inorder, std::vector<int>& postorder) {
        if (postorder.empty())
            return nullptr;
        auto root = new TreeNode(postorder.back());
        std::vector<TreeNode*> ancestors{root};
        int inorder_index = static_cast<int>(inorder.size()) - 1;
        for (int index = static_cast<int>(postorder.size()) - 2; index >= 0; --index) {
            auto node = new TreeNode(postorder[index]);
            auto parent = ancestors.back();
            if (parent->val != inorder[inorder_index])
                parent->right = node;
            else {
                while (!ancestors.empty() && ancestors.back()->val == inorder[inorder_index]) {
                    parent = ancestors.back();
                    ancestors.pop_back();
                    --inorder_index;
                }
                parent->left = node;
            }
            ancestors.push_back(node);
        }
        return root;
    }
};
