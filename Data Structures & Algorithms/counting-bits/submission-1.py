class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0

        while n:
            res += n & 1
            n >>= 1
        
        return res

    def countBits(self, n: int) -> List[int]:
        res = [0]

        for i in range(1, n + 1):
            res.append(self.hammingWeight(i))
        
        return res