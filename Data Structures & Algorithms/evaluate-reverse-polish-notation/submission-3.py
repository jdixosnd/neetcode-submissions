class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        OPERANDS  = ("+","-","*","/")
        elems = []
        for elem in tokens:
            if elem in OPERANDS:
                elem1 = int(elems.pop())
                elem2 = int(elems.pop())
                if elem == "*":
                    elems.append(elem1 * elem2)
                elif elem == "+":
                    elems.append(elem1 + elem2)
                elif elem == "/":
                    elems.append(int(elem2 / elem1) )
                elif elem == "-":
                    elems.append(elem2 - elem1)
            else:
                elems.append(elem)
        return int(elems.pop())