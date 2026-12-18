
"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return 

        return self.copyRandomListV2(head)

    def copyRandomListV2(self, head: 'Node') -> 'Node':
        
        curr = head
        while curr:
            nxt = curr.next
            curr.next = Node(curr.val, nxt)
            curr = curr.next.next

        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        """
            OG 3 -> 4 -> 5
            new 3 -> 3' -> 4 -> 4' -> 5 -> 5'

            initiate dummy = 0 -> new
            iterate through new
            set dummy.next = curr.next
            0 -> 3'
            set curr.next = curr.next.next
            3 -> 4
            curr = curr.next
        """
        dummy = Node(0, head)
        copy = dummy

        curr = head
        while curr:
            copy.next = curr.next
            curr.next = curr.next.next

            copy = copy.next
            curr = curr.next

        return dummy.next


    def copyRandomListV1(self, head: 'Node') -> 'Node':

        copy = {}

        curr = head
        while curr:
            copy[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:
            copy[curr].next = copy.get(curr.next)
            if curr.random:
                copy[curr].random = copy.get(curr.random)
            curr = curr.next

        return copy[head]
        """
            3 -> 4 -> 5 -> null
        """