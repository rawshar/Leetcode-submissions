class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        wl=0
        max_size=0
        count = {}
        for i in range(len(s)):
            if count.get(s[i],-1)==-1:
                count[s[i]]=i
            else :
                wl = max(count.get(s[i])+1,wl)
                count[s[i]]=i
            max_size = max(max_size,(i-wl+1))
            #print(wl,i,max_size)
        return max_size
