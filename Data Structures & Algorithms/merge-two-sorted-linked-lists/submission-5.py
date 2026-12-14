# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        if not list1:
            return list2
        if not list2:
            return list1

        if list1.val>list2.val:
            list1,list2=list2,list1

        a1=list1
        b1=list1.next
        a2=list2
        b2=list2.next

        while a2 and b1:
            if b1.val>a2.val:
                a1.next=a2
                a2.next=b1
                a1=a2
                a2=b2
                if b2:
                    b2=b2.next
            elif b1.val<=a2.val:
                a1=a1.next
                b1=b1.next
        if a2:
            a1.next=a2
        return list1            








