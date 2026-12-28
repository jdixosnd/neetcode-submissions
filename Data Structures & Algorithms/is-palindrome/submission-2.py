class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_list = list(s)
        left =0
        right = len(s) -1
        while left < right:
            while left < len(s)-1 and not s_list[left].isalnum():
                left+=1
            while  right > 0 and not s_list[right].isalnum():
                right-=1
            if left < len(s)-1 and right > 0 and s_list[left].lower() != s_list[right].lower():
                return False
            left+=1
            right-=1
        return True