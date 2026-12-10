class Solution:
    def isValid(self, s: str) -> bool:
        couple = {'(': ')', '{': '}', '[': ']'}
        b = []

        for i in s[::-1]:
            if i in couple: 
                if not b or b[-1] != couple[i]:
                    return False
                b.pop()  
            else:  
                b.append(i)

        return len(b) == 0
