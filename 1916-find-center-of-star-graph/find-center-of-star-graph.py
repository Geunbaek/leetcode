class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges) + 1
        degrees = [0 for _ in range(n + 1)]

        for u, v in edges:
            degrees[u] += 1
            degrees[v] += 1
        
        for i in range(1, n + 1):
            if degrees[i] == n - 1:
                return i
        return -1