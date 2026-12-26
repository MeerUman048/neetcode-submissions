class Solution:
    def isValid(self, s: str) -> bool:
       stack = []
       for ch in s:
        if ch == '(' or ch =='[' or ch =='{' :
            stack.append(ch)   #PUSH
        else:
            if len(stack) == 0:    
                return False
        
            top =stack.pop()

            if ch == ')' and top!= '(' :
                return False
            if ch == '}' and top != '{':
                return False
            if ch == ']' and top != '[':
                return False

       if len(stack) == 0:
            return True
       else:
            return False            

