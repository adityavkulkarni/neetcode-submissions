class Solution:
    def isPalindrome(self, s: str) -> bool:
        chars = "abcdefghijklmnopqrstuvwxyz0123456789" 
        l = 0
        r = len(s) - 1

        while l < r:
            if s[l].lower() not in chars:
                l += 1
            if s[r].lower() not in chars:
                r -= 1
            if l < r and s[r].lower() != s[l].lower():
                print(f"l:{l} {s[l]} r:{r} {s[r]}")
                return False
            l += 1
            r -= 1
        return True