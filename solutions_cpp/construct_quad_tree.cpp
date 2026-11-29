#include <array>
#include <cstddef>
#include <functional>
#include <vector>

class Node {
  public:
    bool val;
    bool isLeaf;
    Node* topLeft;
    Node* topRight;
    Node* bottomLeft;
    Node* bottomRight;
    Node(bool value, bool leaf, Node* tl = nullptr, Node* tr = nullptr, Node* bl = nullptr,
         Node* br = nullptr)
        : val(value), isLeaf(leaf), topLeft(tl), topRight(tr), bottomLeft(bl), bottomRight(br) {}
};
class Solution {
  public:
    Node* construct(const std::vector<std::vector<int>>& grid) {
        std::function<Node*(std::size_t, std::size_t, std::size_t)> build =
            [&](auto row, auto col, auto size) -> Node* {
            if (size == 1)
                return new Node(grid[row][col] != 0, true);
            const auto half = size / 2;
            std::array<Node*, 4> children{{build(row, col, half), build(row, col + half, half),
                                           build(row + half, col, half),
                                           build(row + half, col + half, half)}};
            bool uniform = true;
            for (auto* child : children)
                if (!child->isLeaf || child->val != children[0]->val)
                    uniform = false;
            if (uniform) {
                const bool value = children[0]->val;
                for (auto* child : children)
                    delete child;
                return new Node(value, true);
            }
            return new Node(false, false, children[0], children[1], children[2], children[3]);
        };
        return build(std::size_t{0}, std::size_t{0}, grid.size());
    }
};
