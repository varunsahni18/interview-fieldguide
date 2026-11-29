// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <limits>
#include <stdexcept>
#include <unordered_map>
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
    int maxPathSum(TreeNode* root) {
        if (!root)
            throw std::invalid_argument("nonempty tree required");
        std::unordered_map<TreeNode*, long long> gains{{nullptr, 0}};
        long long best = std::numeric_limits<long long>::lowest();
        std::vector<std::pair<TreeNode*, bool>> pending{{root, false}};
        while (!pending.empty()) {
            auto [node, ready] = pending.back();
            pending.pop_back();
            if (ready) {
                long long left = std::max(0LL, gains.at(node->left));
                long long right = std::max(0LL, gains.at(node->right));
                best = std::max(best, node->val + left + right);
                gains[node] = node->val + std::max(left, right);
            } else {
                pending.emplace_back(node, true);
                if (node->left)
                    pending.emplace_back(node->left, false);
                if (node->right)
                    pending.emplace_back(node->right, false);
            }
        }
        return static_cast<int>(best);
    }
};
