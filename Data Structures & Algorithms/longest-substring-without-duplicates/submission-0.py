class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)

        longest = 0
        j = 0
        seen = set()
        for i in range(n):
            while j < n and s[j] not in seen:
                seen.add(s[j])
                longest = max(longest, len(seen))
                j += 1
            seen.remove(s[i])

        return longest


