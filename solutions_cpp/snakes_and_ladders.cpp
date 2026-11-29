// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <algorithm>
#include <queue>
#include <vector>

class Solution {
  public:
    int snakesAndLadders(std::vector<std::vector<int>>& board) {
        int side = static_cast<int>(board.size()), goal = side * side;
        auto destination = [&](int square) {
            int level = (square - 1) / side, offset = (square - 1) % side;
            int column = level % 2 == 0 ? offset : side - 1 - offset;
            int jump = board[side - 1 - level][column];
            return jump == -1 ? square : jump;
        };
        std::queue<int> pending;
        pending.push(1);
        std::vector<int> distance(goal + 1, -1);
        distance[1] = 0;
        while (!pending.empty()) {
            int square = pending.front();
            pending.pop();
            if (square == goal)
                return distance[square];
            for (int landing = square + 1; landing <= std::min(goal, square + 6); ++landing) {
                int following = destination(landing);
                if (distance[following] == -1) {
                    distance[following] = distance[square] + 1;
                    pending.push(following);
                }
            }
        }
        return -1;
    }
};
