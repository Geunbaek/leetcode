class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        l = 0
        r = sum(nums)

        ans = n
        av = 1_000_000_000_000
        for i in range(n):
            l += nums[i]
            r -= nums[i]
            if i == n - 1:
                avg = min(av, abs(l // (i + 1)))
            else:
                avg = min(av, abs(l // (i + 1) - r // (n - i - 1)))
            if avg < av:
                av = avg
                ans = i
        return ans