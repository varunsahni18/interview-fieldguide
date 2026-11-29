// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <limits>
#include <stdexcept>

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    explicit TreeNode(int value = 0, TreeNode* left_child = nullptr,
                      TreeNode* right_child = nullptr)
        : val(value), left(left_child), right(right_child) {}
};

class Solution {
    static int left_height(TreeNode* node) {
        int height = 0;
        while (node) {
            ++height;
            node = node->left;
        }
        return height;
    }

  public:
    int countNodes(TreeNode* root) {
        long long count = 0;
        while (root) {
            int left = left_height(root->left), right = left_height(root->right);
            int height = left == right ? left : right;
            if (height >= 63)
                throw std::overflow_error("tree count overflow");
            count += 1LL << height;
            root = left == right ? root->right : root->left;
        }
        if (count > std::numeric_limits<int>::max())
            throw std::overflow_error("judge result exceeds int");
        return static_cast<int>(count);
    }
};
