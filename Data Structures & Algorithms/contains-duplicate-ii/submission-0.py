
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        counter= {}
        for pos,val in enumerate(nums):
            if val in counter:
                if pos-counter[val] <=k:
                    return True
                else:
                    counter[val]=pos
            else:
                counter[val]=pos
        return False