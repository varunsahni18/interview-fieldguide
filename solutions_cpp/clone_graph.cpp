// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <unordered_map>
#include <vector>

struct Node {
    int val;
    std::vector<Node*> neighbors;
    explicit Node(int value = 0) : val(value) {}
};
class Solution {
  public:
    Node* cloneGraph(Node* node) {
        if (!node)
            return nullptr;
        std::unordered_map<Node*, Node*> clones{{node, new Node(node->val)}};
        std::vector<Node*> pending{node};
        while (!pending.empty()) {
            auto original = pending.back();
            pending.pop_back();
            for (auto neighbor : original->neighbors) {
                if (!clones.count(neighbor)) {
                    clones[neighbor] = new Node(neighbor->val);
                    pending.push_back(neighbor);
                }
                clones[original]->neighbors.push_back(clones[neighbor]);
            }
        }
        return clones[node];
    }
};
