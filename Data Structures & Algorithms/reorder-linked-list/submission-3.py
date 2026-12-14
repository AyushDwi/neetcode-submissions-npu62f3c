# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head.next or not head.next.next:
            pass
        
        #if a2.next is not present, then different code
        
        else:
            slow=head
            fast=head.next
            while fast and fast.next:
                slow=slow.next
                fast=fast.next.next
            a2=slow.next
            slow.next=None

            curr=a2
            Next=a2.next
            prev=None
            while Next:
                curr.next=prev
                prev=curr
                curr=Next
                Next=Next.next
            curr.next=prev
            a2= curr
            b2=a2.next
            a1=head
            b1=a1.next
        
            while b1 and a2:
                a1.next=a2
                a2.next=b1
                a1=b1
                a2=b2
                if b2:
                    b2=b2.next
                b1=b1.next
            if a2:
                a1.next=a2
              
        





