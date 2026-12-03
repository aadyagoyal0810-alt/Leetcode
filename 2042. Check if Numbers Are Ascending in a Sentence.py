class Solution(object):
    def areNumbersAscending(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l=[]
        a=s.split()
        for i in a:
            if(i.isdigit()):
                l.append(int(i))
        if(len(set(l))==len(l) and l==sorted(l)):
            return True
        else:
            return False
