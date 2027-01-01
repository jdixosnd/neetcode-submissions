class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        key_pad = {
            '2': ["a","b","c"],
            '3': ["d","e","f"],
            '4': ["g","h","i"],
            '5': ["j","k","l"],
            '6': ["m", "n", "o"],
            '7': ["p","q","r","s"],
            '8': ["t","u","v"],
            '9': ["w","x","y","z"]
        }
        ans = []
        n = len(digits)
        def combinations(ind,seq):
            if ind == n:
                if seq:
                    ans.append(seq)
                return
            for val in key_pad[digits[ind]]:
                combinations(ind+1,seq+val)

            
        combinations(0,"")
        return ans
