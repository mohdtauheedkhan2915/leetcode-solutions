class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)

        answer=[1]*n
       
        """here we take prefix instead of extra array to calculate multiplication from the left to right"""

        prefix=1
        for i in range(n):
            answer[i]=prefix
            prefix*=nums[i]

        """Here we take suffix for multiplyig from the right to left"""
        suffix=1
        for i in range(n-1,-1,-1):

            answer[i]*=suffix
            suffix*=nums[i]
        
        return answer
