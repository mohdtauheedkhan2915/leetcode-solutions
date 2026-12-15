class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        left,right=0,n-1
        maxwater=0
        while left<right:
            width=right-left
            minheight=min(height[left],height[right])
            maxwater =max(maxwater,width*minheight)

            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxwater

        