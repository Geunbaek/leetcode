class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        p = { num: [num] for num in nums }

        for n1, n2 in operations:
            p[n2] = p[n1] + [n2]
            del p[n1]
        
        pr = {}

        for k, v in p.items():
            if len(v) != 0:
                pr[v[0]] = v

        for i, num in enumerate(nums):
            if num in pr:
                nums[i] = pr[num][-1]

        return nums

            