class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        std::unordered_map<int, int> map;
        for (auto b : bulbs) {
            if (!map.contains(b)) {
                map[b] = b;
            } else {
                map.erase(b);
            }
        }
        vector<int> output;
        for (int i = 1; i <= 100; ++i) {
            if (map.contains(i)) {
                output.push_back(i);
            }
        }
        return output;
    }
};
