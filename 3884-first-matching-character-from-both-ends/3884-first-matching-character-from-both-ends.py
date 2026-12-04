class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for i in range(0,(len(s)//2) + 1)  :
            if s[i] == s[len(s) - i - 1]:
                return i
        return -1
        