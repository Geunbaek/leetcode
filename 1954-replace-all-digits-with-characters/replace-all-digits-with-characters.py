class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        stack = []
        for i in range(n):
            if i % 2 == 0:
                stack.append(s[i])
            else:
                stack.append(chr(ord(stack[-1]) + int(s[i])))
        return "".join(stack)