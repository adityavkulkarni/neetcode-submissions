class Solution:
    def isPalindrome(self, s: str) -> bool:
        def is_alpha(c):
            return (
                ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9')
            )
        l = 0
        r = len(s) - 1

        while l < r:
            while l < r and not is_alpha(s[l]):
                l += 1
            while l < r and not is_alpha(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1 
            r -= 1
        
        return True