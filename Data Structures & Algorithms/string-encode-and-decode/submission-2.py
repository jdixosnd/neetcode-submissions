class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for word in strs:
            res.append(str(len(word)) + "@" + word)
        return "".join(res)
    def decode(self, s: str) -> List[str]:
        startInd=0
        words = []
        while startInd < len(s):
            loc = s.find("@",startInd)
            ints = s[startInd:loc]
            ints = int(ints)
            words.append(s[loc+1:loc+1+ints])
            startInd = loc+1+ints
        return words