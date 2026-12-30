class Solution {
public:
    string kthDistinct(vector<string>& arr, int k) {
        std::unordered_map<std::string, int> map;
        for (auto s : arr) {
            map[s] += 1;
        }
        for (const auto& it : arr) {
            if (map[it] == 1) {
                k -= 1;
                if (k == 0) {
                    return it;
                }
            }
        }
        return "";
    }
};
