class Node:

    def __init__(self, key: int, val: int, next: Node | None = None, prev: Node | None = None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):
        self._cap = capacity
        self._entries = {}
        self._d_head = Node(0,0)
        self._d_tail = Node(-1,-1)

        self._d_head.next = self._d_tail
        self._d_tail.prev = self._d_head
        

    def get(self, key: int) -> int:
        if key not in self._entries:
            return -1

        node = self._entries[key]
        self._remove_node(node)
        self._add_to_mru(node)

        return node.val
        

    def put(self, key: int, value: int) -> None:
        if key in self._entries:
            node = self._entries[key]
            node.val = value
            self._remove_node(node)
            self._add_to_mru(node)

        else:
            if len(self._entries) == self._cap:
                node = self._d_head.next
                self._remove_node(node)
                del self._entries[node.key]
            
            node = Node(key, value)
            self._entries[key] = node
            self._add_to_mru(node)


    def _add_to_mru(self, node:Node) -> None:
        prev_tail = self._d_tail.prev
        prev_tail.next = node
        node.prev= prev_tail
        node.next = self._d_tail
        self._d_tail.prev = node

    def _remove_node(self, node:Node) -> None:
        prev,nxt = node.prev, node.next

        prev.next = nxt
        nxt.prev = prev
        

    """
        use a double linke list

        MRU - tail
        LRU - head
        start (cap = 4):
        d_head -> 1,2,3 -> d_tail
        get 1
        d_head -> 2,3,1 -> d_tail
        get 3
        d_head -> 2,1,3 -> d_tail
        put 4
        d_head -> 2,1,3,4 -> d_tail
        put 5
        d_head -> 1,3,4,5 -> d_tail
    """