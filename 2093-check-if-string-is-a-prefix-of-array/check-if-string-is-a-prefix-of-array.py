class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        cur = ""

        for word in words:
            if len(cur) == len(s):
                break
            cur += word
        return cur == s