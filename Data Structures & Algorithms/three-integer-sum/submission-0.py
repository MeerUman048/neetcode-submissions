class Solution:
    def threeSum (self,arr:List[int]) -> List[List[int]]:
        arr.sort()
        n = len(arr)
        my_set = set()
        for i in range (n):
            j = i+1
            k = n-1
            while j < k :
                total = arr[i] + arr[j] + arr[k]

                if total < 0 :
                    j +=1
                elif total > 0:
                    k -=1
                else:
                    my_set.add((arr[i],arr[j],arr[k]))
                    j +=1
                    k -=1
        result = []
        for triplet in my_set:
            result.append(list(triplet)) 
        return result                       # TC = 0(n**2)
