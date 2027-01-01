class Solution(object):
    def bitwiseComplement(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=format(n,'b')
        c=''
        for i in a:
            if(i=='0'):
                c+='1'
            else:
                c+='0'
        b=int(c,2)
        return b
