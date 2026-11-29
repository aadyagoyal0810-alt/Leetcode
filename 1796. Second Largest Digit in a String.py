class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=[]
        for i in s:
            if(i.isdigit()):
                l.append(int(i))
        l=list(set(l))
        a=-1
        b=-1
        for i in l:
            if(i>a):
                b=a
                a=i
            elif(i>b):
                b=i
        return b
      
