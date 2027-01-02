class Solution:
    def secondHighest(self, s: str) -> int:
        nums = set()

        for c in s:
            if c.isdigit():
                nums.add(int(c))

        print(nums)
        if len(nums) <= 1:
            return -1
        nums = sorted(nums, reverse=True)
        return nums[1]   