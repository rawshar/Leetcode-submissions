class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        map = {'a':0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6,'h':7,'i':8,'j':9,'k':10,'l':11,'m':12,'n':13,'o':14,'p':15,'q':16,'r':17,'s':18,'t':19,'u':20,'v':21,'w':22,'x':23,'y':24,'z':25}
        l_s1=len(s1)
        l_s2=len(s2)
        if l_s1>l_s2:
            return False
        else:
            s1_map = [0]*26
            s2_map = [0]*26
            for i in range(l_s1) :
                s1_map[map[s1[i]]]+=1
                s2_map[map[s2[i]]]+=1
            l=0
            r=l_s1
            while r<l_s2:
                if s1_map==s2_map:
                    return True
                else:
                    s2_map[map[s2[r]]]+=1
                    s2_map[map[s2[l]]]-=1
                    l+=1
                    r+=1
        return True if s1_map==s2_map else False


        