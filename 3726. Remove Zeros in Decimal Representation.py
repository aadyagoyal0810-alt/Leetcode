class Solution(object):
    def removeZeros(self, n):
        """
        :type n: int
        :rtype: int
        """
        s=str(n)
        a=''
        for i in s:
            if(int(i)!=0):
                a+=i
        return int(a)
