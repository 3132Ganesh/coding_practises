class Solution:
    def resultingString(self, s: str) -> str:
        a=[]
        
        for ch in range(len(s)):
           
            if len(a)!=0: 
                p =abs(ord(a[-1])-ord(s[ch]))   
                if p==1 or p==25:
                    a.pop()
                else:
                    a.append(s[ch])
            else:
                a.append(s[ch])
        return "".join(a)
                    

        



        