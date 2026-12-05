class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for c in s:
            stack.append(c)
            while len(stack) >= 2 and abs(ord(stack[-1]) - ord(stack[-2])) in [1, 25]:
                stack.pop()
                stack.pop()
        return "".join(stack)