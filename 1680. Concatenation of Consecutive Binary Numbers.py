class Solution(object):
    def concatenatedBinary(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=''
        for i in range(1,n+1):
            x=format(i,'b')
            a+=x
        s=int(a,2)
        return s%(10**9+7)
