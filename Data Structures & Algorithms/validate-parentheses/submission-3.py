class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opening = ['(', '[', '{']
        closing = [')', ']', '}']
        for sym in s:
            #print(sym)
            if sym in opening:
                stack.append(sym)
            else:
                if len(stack) == 0:
                    return False
                p = stack.pop()
                if opening.index(p) != closing.index(sym):
                    return False
        if len(stack) == 0:
            return True
        else:
            return False
            
                

        