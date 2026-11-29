// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <unordered_map>
#include <unordered_set>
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
    TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* first, TreeNode* second) {
        if (!root)
            return nullptr;
        std::unordered_map<TreeNode*, TreeNode*> parents{{root, nullptr}};
        std::vector<TreeNode*> pending{root};
        while (!parents.count(first) || !parents.count(second)) {
            if (pending.empty())
                return nullptr;
            auto node = pending.back();
            pending.pop_back();
            for (auto child : {node->left, node->right}) {
                if (child) {
                    parents[child] = node;
                    pending.push_back(child);
                }
            }
        }
        std::unordered_set<TreeNode*> ancestors;
        for (auto current = first; current; current = parents[current])
            ancestors.insert(current);
        auto current = second;
        while (!ancestors.count(current))
            current = parents[current];
        return current;
    }
};
