# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        def middleNode(head):
            temp = head
            count = 0

            while temp:
                temp = temp.next
                count += 1

            a = count // 2
            temp2 = head

            for i in range(a):
                temp2 = temp2.next

            return temp2

        def reverseList(head):
            prev, curr = None, head

            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            return prev

        mid = middleNode(head)
        second = reverseList(mid)

        head1 = head
        head2 = second

        while head2:
            if head1.val != head2.val:
                return False

            head1 = head1.next
            head2 = head2.next

        return True

        