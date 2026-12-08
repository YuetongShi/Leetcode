class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        table = {}
        for i in range(len(nums)):
            table[target - nums[i]] = i
        
        for j in range(len(nums)):
            if nums[j] in table and table[nums[j]] != j:
                return [table[nums[j]], j]
