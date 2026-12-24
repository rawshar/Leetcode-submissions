class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        queue =[]
        max_size=0
        for i in s:
            if i in queue:
                val = queue.pop(0)
                while val != i:
                    val = queue.pop(0)
            queue.append(i)
            max_size = max(max_size,len(queue))
            


        return max_size

        