# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        carry = 0
        res = dummy = ListNode(0, l1)

        while l1 or l2 or carry:
            l1_val = l1.val if l1 else 0
            l2_val = l2.val if l2 else 0

            total = l1_val + l2_val + carry

            dummy.next = ListNode(total % 10)
            carry = total // 10

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

            dummy = dummy.next

        return res.next
        """
        l1: 987
        l2: 4123

        l1,l2,carry,result
        9,4,0,
            13
            node = 13 % 10 = 3, 
            carry = 13 / 10 = 1
        8,1,1, 3
            10,
            node = 10 % 10 = 0
            c = 10 / 10 = 1
        7,2,1, 3 -> 0
            10
            node = 10 % 10 = 0
            c = 10 / 10 = 1
        7,2,1, 3 -> 0 -> 0
        0,3,1
            4
            node = 4 % 10 = 4
            c = 0
        0,0,0 3 -> 0 -> 0 -> 4
        all vars are 0 return res
        """