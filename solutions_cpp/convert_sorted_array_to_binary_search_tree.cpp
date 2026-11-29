#include <cstddef>
#include <functional>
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
    TreeNode* sortedArrayToBST(const std::vector<int>& nums) {
        std::function<TreeNode*(std::size_t, std::size_t)> build =
            [&](std::size_t start, std::size_t stop) -> TreeNode* {
            if (start >= stop)
                return nullptr;
            const auto middle = start + (stop - start) / 2;
            auto* root = new TreeNode(nums[middle]);
            root->left = build(start, middle);
            root->right = build(middle + 1, stop);
            return root;
        };
        return build(0, nums.size());
    }
};
