class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        l=[]
        for i in operations:
            if(i=='D'):
                l.append(2*l[-1])
            elif(i=='C'):
                l.pop()
            elif(i=='+'):
                l.append(l[-1]+l[-2])
            else:
                l.append(int(i))
        return sum(l)
