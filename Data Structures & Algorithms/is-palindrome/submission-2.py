class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        valid = set("abcdefghijklmnopqrstuvwxyz0123456789")
        s = "".join([x for x in s if x in valid])
        L = 0 
        R = len(s) - 1
        while L < R:
            if s[L] != s[R]:
                return False
            L += 1
            R -= 1
        return True