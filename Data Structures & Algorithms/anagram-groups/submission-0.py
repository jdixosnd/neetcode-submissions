from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        answers = []
        processed = set()
        for i in range(len(strs)):
            current = strs[i]
            if current not in processed:
                letters = defaultdict(int)
                matches_with_current = []
                for j in range(len(current)):
                    letters[current[j]]+=1
                
                for k in range(i+1,len(strs)):
                    subject = strs[k]
                    if len(subject) == len(current):
                        candidate_letters = defaultdict(int)
                        for j in range(len(subject)):
                            candidate_letters[subject[j]]+=1
                        is_diff = False
                        for char in candidate_letters.keys():
                            if candidate_letters[char] != letters[char]:
                                is_diff=True
                                break
                        if not is_diff:
                            matches_with_current.append(subject)
                            processed.add(subject)
                matches_with_current.append(current)
                if len(matches_with_current) > 0:
                    answers.append(matches_with_current)
        return answers

        
