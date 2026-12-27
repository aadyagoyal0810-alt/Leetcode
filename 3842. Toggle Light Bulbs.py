class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        a=set(bulbs)
        l=[]
        for i in a:
            if(bulbs.count(i)%2!=0):
                l.append(i)
        l.sort()
        return l
