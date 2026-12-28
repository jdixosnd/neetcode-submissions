from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answers = defaultdict(list)
        for item in strs:
            values = [0]*26
            for c in item:
                values[ord(c)-ord('a')]+=1
            #if set(values) in answers:
            answers[tuple(values)].append(item)
            
        return list(answers.values())