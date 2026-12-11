# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        if list1.val>list2.val:
            list1,list2=list2,list1
        a1=list1
        b1=a1.next
        a2=list2
        b2=a2.next

        while b1 is not None and a2 is not None:
            if b1.val<=a2.val:
                a1=b1
                b1=b1.next
            elif b1.val>a2.val:
                a1.next=a2
                a2.next=b1
                a1=a2
                a2=b2
                if b2:
                    b2=b2.next
        if b1 is None:
            a1.next=a2
        return list1                        










