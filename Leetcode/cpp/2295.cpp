class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        std::unordered_map<int, int> umap;
        for (int i = 0; i < nums.size(); ++i) {
            umap[nums[i]] = i;
        }

        for (auto ops : operations) {
            int index = umap[ops[0]];
            nums[index] = ops[1];
            umap[ops[1]] = index;
            umap.erase(ops[0]);
        }
        return nums;
    }
};
