class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def pal(s):
            return s==s[::-1]
        res=[]
        part=[]
        def bt(i):
            if i==len(s):
                res.append(part.copy())
                return
            for j in range(i, len(s)):
                subs=s[i:j+1]

                if pal(subs):
                    part.append(subs)
                    bt(j+1)
                    part.pop()
        bt(0)
        return res