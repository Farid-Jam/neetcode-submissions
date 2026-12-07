class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        s1Count = [0] * 26
        for c in s1:
            s1Count[ord(c) - ord('a')] += 1

        window = [0] * 26
        matches = 0

        for i in range(26):
            if s1Count[i] == window[i]:
                matches += 1

        l = 0
        for r in range(len(s2)):
            idx = ord(s2[r]) - ord('a')
            window[idx] += 1

            if window[idx] - 1 == s1Count[idx]:
                matches -= 1
            elif window[idx] == s1Count[idx]:
                matches += 1
            
            while window[idx] > s1Count[idx]:
                lIdx = ord(s2[l]) - ord('a')
                window[lIdx] -= 1

                if window[lIdx] + 1 == s1Count[lIdx]:
                    matches -= 1
                elif window[lIdx] == s1Count[lIdx]:
                    matches += 1
                
                l += 1
            
            if matches == 26:
                return True
        
        return False