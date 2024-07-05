class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        for i in range (len(nums)):
            diferencia = target - nums[i]
            
            for j in range (len(nums)):
                if (nums[j] == diferencia) and (j != i):
                    return [i,j]
        