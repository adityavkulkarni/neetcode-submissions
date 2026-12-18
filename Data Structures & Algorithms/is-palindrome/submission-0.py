class Solution:
    def isPalindrome(self, s: str) -> bool:
        L = 0 
        R = len(s) - 1
        valid = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")
        while L < R:
            if s[L] in valid and s[R] in valid:
                if s[L] != s[R]:
                    return False
            L += 1
            R -= 1
        return True