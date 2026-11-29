// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <queue>
#include <string>
#include <unordered_set>
#include <utility>
#include <vector>

class Solution {
  public:
    int minMutation(std::string startGene, std::string endGene, std::vector<std::string>& bank) {
        if (startGene == endGene)
            return 0;
        std::unordered_set<std::string> unseen(bank.begin(), bank.end());
        if (!unseen.count(endGene))
            return -1;
        unseen.erase(startGene);
        std::queue<std::pair<std::string, int>> pending;
        pending.emplace(startGene, 0);
        while (!pending.empty()) {
            auto [gene, distance] = pending.front();
            pending.pop();
            for (std::size_t index = 0; index < gene.size(); ++index) {
                for (char base : std::string("ACGT")) {
                    if (base == gene[index])
                        continue;
                    auto candidate = gene;
                    candidate[index] = base;
                    if (candidate == endGene)
                        return distance + 1;
                    if (unseen.erase(candidate))
                        pending.emplace(candidate, distance + 1);
                }
            }
        }
        return -1;
    }
};
