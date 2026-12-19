class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_count = {}
        for c in s1:
            s1_count[c] = s1_count.get(c, 0) + 1

        s2_window = {}

        for i in range(len(s1)):
            s2_window[s2[i]] = s2_window.get(s2[i], 0) + 1

        l, r = 0, len(s1)
        while r < len(s2):
            print(s1_count, s2_window)
            if s1_count == s2_window:
                return True
            s2_window[s2[r]] = s2_window.get(s2[r], 0) + 1
            s2_window[s2[l]] = s2_window.get(s2[l], 0) - 1
            if not s2_window[s2[l]]:
                s2_window.pop(s2[l])

            l += 1
            r += 1

        if s1_count == s2_window:
            return True
        
        return False