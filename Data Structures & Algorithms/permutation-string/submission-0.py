from collections import Counter,defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        values = Counter(s1)
        left = 0
        n = len(s1)
        running_freq = defaultdict(int)
        for right in range(len(s2)):
            running_freq[s2[right]]+=1

            if right-left+1 > n:
                
                running_freq[s2[left]]-=1
                if running_freq[s2[left]] == 0:
                    del running_freq[s2[left]]
                left+=1
            if running_freq == values:
                return True
        return False
