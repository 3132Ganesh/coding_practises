class Solution:
    def replaceDigits(self, s: str) -> str:
        l=[ ch for ch in s]
        for i in range(1,len(l),2):
            pr_ch=l[i-1]
            sh_am=int(l[i])
            l[i]=chr(ord(pr_ch)+sh_am)
        return "".join(l)

        