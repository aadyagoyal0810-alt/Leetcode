class Solution(object):
    def convertToBase7(self, num):
        """
        :type num: int
        :rtype: str
        """
        a=abs(num)
        x=0
        i=''
        b=0
        while(a>0):
            x=a%7
            i+=str(x)
            a//=7
            b+=1
        if(num>0):
            return i[::-1]
        elif(num==0):
            return '0'
        else:
            return '-'+i[::-1]
        
