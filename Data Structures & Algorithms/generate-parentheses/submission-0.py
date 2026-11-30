class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stak=[]
        res=[]

        def bt(on,cn):
            if on==cn==n:
                res.append("".join(stak))
                return
            
            if on<n:
                stak.append("(")
                bt(on+1,cn)
                stak.pop()
            if cn<on:
                stak.append(")")
                bt(on,cn+1)
                stak.pop()
        bt(0,0)
        return res

        