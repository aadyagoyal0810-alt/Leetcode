class Solution(object):
    def findComplement(self, num):
        """
        :type num: int
        :rtype: int
        """
        a=format(num, 'b')
        b=''
        for i in a:
            if(i=='0'):
                b+='1'
            else:
                b+='0'
        b=int(b, 2)
        return b
