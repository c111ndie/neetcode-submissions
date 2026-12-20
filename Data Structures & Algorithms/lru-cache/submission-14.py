class ListNode:
    def __init__(self, key=0, val=0, prev=None, next=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.lru_map = {}
        self.cap = capacity
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next, self.tail.prev = self.tail, self.head
    
    def insert(self, node):
        prev = self.tail.prev
        self.tail.prev = prev.next = node
        node.prev, node.next = prev, self.tail
    
    def delete(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def get(self, key: int) -> int:
        if key not in self.lru_map:
            return -1
        node = self.lru_map[key]
        new_node = ListNode(node.key, node.val)
        self.delete(node)
        self.insert(new_node)
        self.lru_map[key] = new_node
        return new_node.val        

    def put(self, key: int, value: int) -> None:
        node = ListNode(key, value)
        if key in self.lru_map:
            self.delete(self.lru_map[key])
        elif len(self.lru_map) == self.cap:
            to_be_del = self.head.next
            del self.lru_map[to_be_del.key]
            self.delete(to_be_del)
        self.insert(node)
        self.lru_map[key] = node
        
