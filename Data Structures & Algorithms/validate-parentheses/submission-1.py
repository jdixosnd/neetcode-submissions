class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for w in s:
            if w == "}":
                if stack and stack[-1] == "{":
                    stack.pop()
                else:
                    return False

            elif w == "]":
                if stack and stack[-1] == "[":
                    stack.pop()      
                else:
                    return False
            elif w == ")":
                if stack and stack[-1] == "(":
                    stack.pop()      
                else:
                    return False
            else: 
                stack.append(w)
        if stack:
            return False
        else:
            return True
              