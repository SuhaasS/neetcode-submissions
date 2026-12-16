class Solution:
    def isAlphanumeric(self, c: str) -> bool:
        if ('a' <= c and c <= 'z') or \
            ('0' <= c and c <= '9'):
            return True
        return False

    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        left = 0
        right = len(s) - 1
        while left < right:
            if self.isAlphanumeric(s[left]) and self.isAlphanumeric(s[right]):
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            elif not self.isAlphanumeric(s[left]):
                left += 1
            else:
                right -= 1
        return True