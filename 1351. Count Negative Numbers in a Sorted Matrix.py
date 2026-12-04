class Solution(object):
    def countNegatives(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        a=0
        for i in grid:
            for j in i:
                if(j<0):
                    a+=1
        return a
