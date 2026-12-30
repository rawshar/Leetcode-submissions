import math
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l=0
        flag =False
        for r in range(len(arr)):
            #print(l,r,arr[r])
            if flag:
                break
            if r-l >= k:
                if abs(arr[r]-x) < abs(arr[l]-x) or (arr[l]==arr[r]):
                    l+=1
                else:
                    flag=True
        return arr[l:(l+k)]