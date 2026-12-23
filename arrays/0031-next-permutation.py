n=len(nums)
        
        """We are trying to find the pivot here"""
        pivot=-1
        for i in range(n-2,-1,-1):
            if nums[i]<nums[i+1]:
                pivot=i
                break

        """If the pivot is still -1 then the array is in ascending order and we have to revese it """

        if pivot==-1:
            nums.reverse()
            return

        """Now that we have found the pivot we are going to find the number greater than pivot from the right most side of the Array"""

        for j in range(n-1,pivot,-1):
            if nums[j]>nums[pivot]:
                nums[pivot],nums[j]=nums[j],nums[pivot]
                break

        """Now we have to reverse the array from the pivot+1"""

        left,right=pivot+1,n-1

        while left<right:
            nums[left],nums[right]=nums[right],nums[left]
            left+=1
            right-=1