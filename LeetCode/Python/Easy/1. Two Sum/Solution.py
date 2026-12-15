class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # Dictionary to store value -> index mapping
        seen = {}
        
        for i, num in enumerate(nums):
            complement = target - num
            # If complement exists in dictionary, we found the pair
            if complement in seen:
                return [seen[complement], i]
            # Otherwise, store the current number with its index
            seen[num] = i