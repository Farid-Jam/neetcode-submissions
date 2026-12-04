class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(str(len(s)))
            encoded.append("#")
            encoded.append(s)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        decoded = []

        l, r = 0, 0
        while r < len(s):
            if s[r] == "#":
                length = int(s[l:r])
                l = r + 1
                decoded.append(s[l : l + length])
                l = l + length
                r = l
            r += 1
        
        return decoded
