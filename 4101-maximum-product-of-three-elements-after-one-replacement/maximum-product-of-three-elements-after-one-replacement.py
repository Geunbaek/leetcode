class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key = lambda x: -abs(x))
        mul = 100_000
        for i in range(2):
            mul *= nums[i]
        return abs(mul)