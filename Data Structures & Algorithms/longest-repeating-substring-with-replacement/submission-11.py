class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)

        changed = 0
        longest = 0
        j = 0
        i = 0
        while i < n:
            if i > 0 and s[i] == s[i - 1]:
                i += 1
                continue
            j = i
            while j < n and (s[j] == s[i] or changed < k):
                #print(i, j)
                if s[j] != s[i]:
                    changed += 1
                longest = max(longest, j - i + 1)
                j += 1
            
            if j == n and changed < k:
                longest = min(n, max(longest, j - i + k - changed))
                
            changed = 0
            i += 1
            
        return longest

