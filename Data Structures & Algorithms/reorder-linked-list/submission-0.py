# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        curr = head
        built = [head]
        while curr.next:
            built.append(curr.next)
            curr = curr.next

        if not built:
            return None

        mid = (len(built) + 1) // 2

        firstHalf = built[:mid]
        secondHalf = built[mid:]

        curr = firstHalf.pop(0)

        while secondHalf:
            curr.next = secondHalf.pop()
            curr = curr.next

            if firstHalf:
                curr.next = firstHalf.pop(0)
                curr = curr.next

            curr.next = None 

            

            