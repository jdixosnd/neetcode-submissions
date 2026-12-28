class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([str(len(st))+"#"+st for st in strs])
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            # Find the delimiter that separates the length from content
            j = s.find('#', i)
            length = int(s[i:j])
            # Slice exactly 'length' characters
            word = s[j + 1 : j + 1 + length]
            res.append(word)
            # Move pointer past the current word
            i = j + 1 + length
        return res