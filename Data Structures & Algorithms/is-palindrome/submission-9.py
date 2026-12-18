class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        def alpha(c):
            return (
                ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9')
            )

        while l < r:
            while l < r and not alpha(s[l]):
                l += 1
            while l < r and not alpha(s[r]):
                r -= 1
            if l < r and s[r].lower() != s[l].lower():
                print(f"l:{l} {s[l]} r:{r} {s[r]}")
                return False
            l += 1
            r -= 1
        return True