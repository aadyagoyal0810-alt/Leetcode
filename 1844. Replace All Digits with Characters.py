class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        z=''
        a='abcdefghijklmnopqrstuvwxyz'
        for i in range(len(s)):
            if(s[i].isdigit()):
                z+=a[a.index(s[i-1])+int(s[i])]
            else:
                z+=s[i]
        return z  
