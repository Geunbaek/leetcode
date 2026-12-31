class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        (u1, v1), e2 = edges[0], edges[1]

        return u1 if u1 in e2 else v1