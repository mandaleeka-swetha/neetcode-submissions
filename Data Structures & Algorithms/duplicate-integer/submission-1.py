class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict_nums = {}
        for i in nums:
            dict_nums[i] = 0
        return len(dict_nums.keys()) != len(nums)