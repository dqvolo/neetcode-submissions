# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        temp=head
        count=0
        res=[]
        while temp!=None:
            temp=temp.next
            count+=1
        a=count//2
        i=0
        temp2=head
        while i<a:
            temp2=temp2.next
            i+=1
        return temp2

        
        