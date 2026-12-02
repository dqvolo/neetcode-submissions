class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        pass
        stack = []

        for digit in num:
            while stack and k > 0 and stack[-1] > digit:
                stack.pop()
                k-=1
            stack.append(digit)
        while k>0:
            stack.pop()
            k-=1
        res="".join(stack).lstrip("0")

        if not res:
            return "0"
        return res