# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthLargestLevelSum(self, root: Optional[TreeNode], k: int) -> int:
        from collections import deque

        if not root:
            return -1

        q=deque([root])
        sums=[]

        while q:
            size=len(q)
            lvlsum=0

            for i in range(size):
                node=q.popleft()
                lvlsum+=node.val

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            sums.append(lvlsum)
        sums.sort(reverse=True)

        if k>len(sums):
            return -1
        return sums[k-1]
        



                
                