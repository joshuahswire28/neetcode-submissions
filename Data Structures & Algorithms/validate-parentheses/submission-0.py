class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            if char == '{' or char == '[' or char == '(':
                stack.append(char)
            else:
                comp = ""
                if char == '}':
                    comp = '{'
                if char == ')':
                    comp = '('
                if char == ']':
                    comp = '['

                if not stack or comp != stack.pop():
                    return False
                
        if not stack:
            return True
        
        return False




