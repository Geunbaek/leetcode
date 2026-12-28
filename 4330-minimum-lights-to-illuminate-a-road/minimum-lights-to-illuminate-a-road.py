class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        dp = [0 for _ in range(n)]

        for i in range(n):
            light = lights[i]
            if light > 0:
                dp[max(0, i - light)] += 1
                if (i + light + 1) < n:
                    dp[i + light + 1] -= 1
        prefix = [0]

        for num in dp:
            prefix.append(prefix[-1] + num)

        count = 0
        answer = 0
        for l in prefix[1:]:
            if l == 0:
                count += 1
            else:
                if count > 0:
                    answer += math.ceil(count / 3)
                count = 0
        if count > 0:
            answer += math.ceil(count / 3)
        return answer
        