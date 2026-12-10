class Solution(object):
    def getCommon(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: int
        """
        if(len(set(nums1)&set(nums2))==0):
            return -1
        else:
            for i in nums1:
                if(i in nums2):
                    return i
