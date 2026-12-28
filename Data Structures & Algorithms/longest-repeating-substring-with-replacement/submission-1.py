from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0 
        ans = 0
        count = defaultdict(int)
        for right in range(len(s)):
            count[s[right]]+=1
            window_len = right-left+1
            while window_len - max(count.values()) > k:
                count[s[left]]-=1
                left+=1
                window_len = right-left+1
            ans = max(ans,window_len)
        return ans

                    

            