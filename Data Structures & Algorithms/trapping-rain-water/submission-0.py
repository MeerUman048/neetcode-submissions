class Solution:
    def trap(self,ht: List[int]) -> int:
        left = 0
        right = len (ht) - 1

        left_max = 0
        right_max = 0
        water = 0

        while left < right :
            if ht [left] < ht[right] :
                if ht[left] >= left_max:
                    left_max = ht [left]
                else:
                    water += left_max - ht[left]
                left +=1

            else:
                if ht[right] >= right_max:
                    right_max = ht[right]
                else:
                    water += right_max - ht[right]
                right -=1
        return water                     #TC = O(n)