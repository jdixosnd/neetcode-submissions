class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        elems = set()
        left = 0
        ans = 0
        for right in range(len(s)):
            if s[right] in elems:
                while s[left]!= s[right]:
                    elems.remove(s[left])
                    left+=1
                left+=1
            elems.add(s[right])
            ans = max(ans,right-left+1)
        return ans
