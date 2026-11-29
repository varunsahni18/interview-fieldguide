// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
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
    TreeNode* buildTree(std::vector<int>& preorder, std::vector<int>& inorder) {
        if (preorder.empty())
            return nullptr;
        auto root = new TreeNode(preorder.front());
        std::vector<TreeNode*> ancestors{root};
        std::size_t inorder_index = 0;
        for (std::size_t index = 1; index < preorder.size(); ++index) {
            auto node = new TreeNode(preorder[index]);
            auto parent = ancestors.back();
            if (parent->val != inorder[inorder_index])
                parent->left = node;
            else {
                while (!ancestors.empty() && ancestors.back()->val == inorder[inorder_index]) {
                    parent = ancestors.back();
                    ancestors.pop_back();
                    ++inorder_index;
                }
                parent->right = node;
            }
            ancestors.push_back(node);
        }
        return root;
    }
};
