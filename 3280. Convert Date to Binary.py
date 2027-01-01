class Solution(object):
    def convertDateToBinary(self, date):
        """
        :type date: str
        :rtype: str
        """
        a=date.split('-')
        s=''
        l=[]
        for i in a:
            i=int(i)
            n=format(i,'b')
            l.append(n)
        p='-'.join(l)
        return p
