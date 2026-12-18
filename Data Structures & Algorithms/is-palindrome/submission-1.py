class Solution:
    def isPalindrome(self, s: str) -> bool:
        L = 0 
        R = len(s) - 1
        s = s.lower()
        valid = set("abcdefghijklmnopqrstuvwxyz0123456789")
        while L < R:
            while s[L] not in valid:
                L += 1
            while s[R] not in valid:
                R -= 1
            if s[L] != s[R]:
                return False
            L += 1
            R -= 1
        return True