class Solution:
    def canAliceWin(self, n: int) -> bool:
        a=10
        alice=True
        while n>=a:
            n-=a
            a-=1
            alice= not alice
        if alice:
            return False
        else:
            return True

        


        