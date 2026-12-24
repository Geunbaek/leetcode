class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        dp = [0] * n
        for i in range(n):
            if hamsters[i] == ".":
                continue
            
            can_next = i + 1 < n and hamsters[i + 1] == "."
            can_prev = i - 1 >= 0 and hamsters[i - 1] == "."
            if can_next:
                if can_prev and dp[i - 1] == 1:
                    continue
                dp[i + 1] = 1
                continue
            if can_prev:
                dp[i - 1] = 1
                continue
            return -1
        return sum(dp)