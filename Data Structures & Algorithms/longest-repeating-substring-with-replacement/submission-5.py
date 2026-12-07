class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        count = [0] * 26
        res = 0

        for r in range(len(s)):
            count[ord(s[r]) - ord('A')] += 1
            mostFreq = max(count)

            while r - l + 1 - k > mostFreq:
                count[ord(s[l]) - ord('A')] -= 1
                l += 1
                mostFreq = max(count)
            
            res = max(res, r - l + 1)
        
        return res