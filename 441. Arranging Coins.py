class Solution(object):
    def arrangeCoins(self, n):
        """
        :type n: int
        :rtype: int
        """
        s=n
        x=1
        i=0
        while(s>=0):
            s-=x
            x+=1
            i+=1
        i-=1
        return i
