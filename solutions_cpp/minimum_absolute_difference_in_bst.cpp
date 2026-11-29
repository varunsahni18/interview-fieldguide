// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <limits>
#include <optional>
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
    int getMinimumDifference(TreeNode* root) {
        std::vector<TreeNode*> ancestors;
        std::optional<int> previous;
        long long minimum = std::numeric_limits<long long>::max();
        while (root || !ancestors.empty()) {
            while (root) {
                ancestors.push_back(root);
                root = root->left;
            }
            root = ancestors.back();
            ancestors.pop_back();
            if (previous)
                minimum = std::min(minimum, static_cast<long long>(root->val) - *previous);
            previous = root->val;
            root = root->right;
        }
        if (minimum == std::numeric_limits<long long>::max())
            throw std::invalid_argument("need two nodes");
        return static_cast<int>(minimum);
    }
};
