class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l=[]
        for i in s:
            if(i not in l):
                l.append(i)
        z=[]
        for i in l:
            z.append(s.count(i))
        if(len(set(z))==1):
            return True
        else:
            return False
