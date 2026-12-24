class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter= {}
        res =0
        l=0
        for i in range(len(s)):
            counter[s[i]]=counter.get(s[i],0)+1

            while (i-l+1) - max(counter.values()) > k:
                counter[s[l]]-=1
                l+=1
            res = max(res,(i-l+1))

        return res
        