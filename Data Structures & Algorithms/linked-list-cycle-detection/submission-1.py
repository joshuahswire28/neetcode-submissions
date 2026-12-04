# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        if not head:
            return False
        curr = head
        seen = set()
        seen.add(head)

        while curr.next:
            if curr.next in seen:
                return True
            else:
                seen.add(curr.next)
                curr = curr.next

        return False