// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

class RatioUnionFind {
    std::unordered_map<std::string, std::string> parent;
    std::unordered_map<std::string, double> weight;
    std::unordered_map<std::string, std::size_t> size;

  public:
    std::pair<std::string, double> find(const std::string& item) {
        std::vector<std::string> path;
        auto root = item;
        while (parent.at(root) != root) {
            path.push_back(root);
            root = parent.at(root);
        }
        double ratio = 1;
        for (auto position = path.rbegin(); position != path.rend(); ++position) {
            ratio *= weight.at(*position);
            parent[*position] = root;
            weight[*position] = ratio;
        }
        return {root, weight.at(item)};
    }
    void add_equation(const std::string& left, const std::string& right, double value) {
        for (const auto& item : {left, right}) {
            if (!parent.count(item)) {
                parent[item] = item;
                weight[item] = 1;
                size[item] = 1;
            }
        }
        auto [left_root, left_ratio] = find(left);
        auto [right_root, right_ratio] = find(right);
        if (left_root == right_root)
            return;
        if (size[left_root] < size[right_root]) {
            parent[left_root] = right_root;
            weight[left_root] = value * right_ratio / left_ratio;
            size[right_root] += size[left_root];
        } else {
            parent[right_root] = left_root;
            weight[right_root] = left_ratio / (value * right_ratio);
            size[left_root] += size[right_root];
        }
    }
    double ratio(const std::string& left, const std::string& right) {
        if (!parent.count(left) || !parent.count(right))
            return -1;
        auto [left_root, left_ratio] = find(left);
        auto [right_root, right_ratio] = find(right);
        return left_root == right_root ? left_ratio / right_ratio : -1;
    }
};
class Solution {
  public:
    std::vector<double> calcEquation(std::vector<std::vector<std::string>>& equations,
                                     std::vector<double>& values,
                                     std::vector<std::vector<std::string>>& queries) {
        RatioUnionFind ratios;
        for (std::size_t index = 0; index < equations.size(); ++index)
            ratios.add_equation(equations[index][0], equations[index][1], values[index]);
        std::vector<double> result;
        for (const auto& query : queries)
            result.push_back(ratios.ratio(query[0], query[1]));
        return result;
    }
};
