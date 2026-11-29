// C++17. Returned raw tree/list/graph nodes are owned by the caller.
#include <cstddef>
#include <string>
#include <utility>
#include <vector>

class Solution {
  public:
    std::string simplifyPath(const std::string& path) {
        std::vector<std::string> directories;
        for (std::size_t start = 0; start <= path.size();) {
            auto end = path.find('/', start);
            if (end == std::string::npos)
                end = path.size();
            auto component = path.substr(start, end - start);
            if (component == "..") {
                if (!directories.empty())
                    directories.pop_back();
            } else if (!component.empty() && component != ".")
                directories.push_back(std::move(component));
            if (end == path.size())
                break;
            start = end + 1;
        }
        std::string result;
        for (const auto& component : directories)
            result += '/' + component;
        return result.empty() ? "/" : result;
    }
};
