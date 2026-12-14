class Solution(object):
    def findGCD(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a=min(nums)
        b=max(nums)
        for i in range(b,0,-1):
            if(b%i==0 and a%i==0):
                return i
