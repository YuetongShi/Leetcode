# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        output = []
        carry = 0
        
        # Iterate through the two linked lists
        while l1 is not None and l2 is not None:
            temp_sum = l1.val + l2.val + carry
            carry = temp_sum // 10          # Record carry
            output.append(temp_sum % 10)
            l1 = l1.next
            l2 = l2.next
            
        # If l1 is longer
        while l1 is not None:
            temp_sum = l1.val + carry
            carry = temp_sum // 10
            output.append(temp_sum % 10)
            l1 = l1.next
            
        # If l2 is longer
        while l2 is not None:
            temp_sum = l2.val + carry
            carry = temp_sum // 10
            output.append(temp_sum % 10)
            l2 = l2.next
            
        # If carry exist at the last bit
        if carry > 0:
            output.append(carry)
            
        # Make output a linked list
        dummy = ListNode(0)
        curr = dummy
        for num in output:
            curr.next = ListNode(num)
            curr = curr.next
            
        return dummy.next
