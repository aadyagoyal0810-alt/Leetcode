class Solution(object):
    def sumBase(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        a=abs(n)
        x=0
        i=''
        b=0
        while(a>0):
            x=a%k
            i+=str(x)
            a//=k
            b+=1
        s=0
        for j in i:
            s+=int(j)
        return s
