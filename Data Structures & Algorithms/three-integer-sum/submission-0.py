class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range (len(nums)):

            if i > 0 and nums [i] == nums [ i - 1]:   #skip duplicate first elements
                continue

            left = i+1
            right =len (nums) - 1

            while left < right:
                total = nums[i] + nums [left] + nums [right]
                
                if total == 0:
                    result.append([nums[i],nums[left],nums[right]])
                    
                    left += 1
                    right -= 1
                    while left < right and nums [left] == nums [left - 1]:  #skip duplicate left values 
                        left += 1  

                    while left < right  and nums [right] ==nums[right + 1]:  # skip duplicate rt elements
                        right -= 1

                elif total < 0:
                    left += 1
                else:
                    right -= 1       
        return result   #TIME COMPLEXITY = O(n**2)
