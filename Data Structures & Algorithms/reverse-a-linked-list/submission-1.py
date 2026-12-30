# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            nxt = curr.next      # 1. save the next node
            curr.next = prev     # 2. flip the pointer
            prev = curr          # 3. move prev forward
            curr = nxt           # 4. move curr forward

        return prev              # prev is the new head
        