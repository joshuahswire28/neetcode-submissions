# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head:
            return None
        stack = [head]
        curr = head

        while curr.next != None:
            stack.append(curr.next)
            curr = curr.next
        
   
        head = stack.pop()
        curr = head


        while stack:
            temp = stack.pop()
            curr.next = temp
            curr = temp
        curr.next = None
        
        return head


            
            
        