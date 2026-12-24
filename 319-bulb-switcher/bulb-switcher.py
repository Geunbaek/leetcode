class Solution:
    def bulbSwitch(self, n: int) -> int:
        now = 0
        odd = 1
        ans = 0
        while now <= n:
            now += odd
            odd += 2
            ans += 1
        return ans - 1