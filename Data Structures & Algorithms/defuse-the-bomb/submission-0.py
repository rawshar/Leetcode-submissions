class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        lc=len(code)
        final = [0]*lc
        if k == 0:
            return final
        elif k >0:
            l=0
            sum=0
            for r in range(1,lc+k):
                #print(l,r)
                
                sum+=code[r%lc]
                if r-l == k:
                    final[l]=sum
                    l+=1
                
                    sum-=code[l%lc]
                    
        else:
            l=lc-1
            sum=0
            for r in range(l-1,k-1,-1):
                #print(l,r)
                sum+=code[r]
                if r-l == k:
                    final[l]=sum
                    l-=1
                    sum-=code[l]
                
        return final

        