# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        if not head.next:
            return head

        curr=head
        prev=None
        Next=curr.next

        while Next:
            curr.next=prev
            prev=curr
            curr=Next
            Next=Next.next
        curr.next=prev
        head=curr
        return head    








