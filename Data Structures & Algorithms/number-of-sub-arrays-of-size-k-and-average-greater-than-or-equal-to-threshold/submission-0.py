class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        '''
        average 
        window of size k 
        '''
        l=0
        counter = 0
        curr_sum=0
        for r in range(len(arr)):
            curr_sum+=arr[r]
            if r-l +1 == k:
                if curr_sum//k >= threshold:
                    counter+=1
                curr_sum-=arr[l]
                l+=1
        return counter