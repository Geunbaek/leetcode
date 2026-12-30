class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c = Counter(arr)

        unique = []

        for a in arr:
            if a in c and c[a] == 1:
                unique.append(a)
        if len(unique) < k:
            return ""

        return unique[k - 1]