class Solution(object):
    def canAliceWin(self, n):
        turn='a'
        for i in range(10,0,-1):
            if n>=i:
                n=n-i
                if turn=='a':
                    turn='b'
                else: 
                    turn='a'
            else:
                if turn=='a':
                    return False
                return True