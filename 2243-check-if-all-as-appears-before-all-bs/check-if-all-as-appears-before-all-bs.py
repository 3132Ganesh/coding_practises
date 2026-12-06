class Solution:
    def checkString(self, s: str) -> bool:
        x=False
        for ch in s:
            if  x==True and ch=='a':
                return False
            elif ch=='b':
                x=True
        return True
        