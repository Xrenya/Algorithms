class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mapping = defaultdict(int)

        for i, v in enumerate(nums):
            mapping[v] = i

        for u, v in operations:
            index = mapping[u]
            nums[index] = v
            mapping.pop(u)
            mapping[v] = index

        return nums
