class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """         
        n=format(n, 'b') 
        x=n.count('1')
        return x
