class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def insert_at_pos(head, data, pos):
    new_node = Node(data)

    if pos == 1:
        new_node.next = head
        if head:
            head.prev = new_node
        return new_node

    cur = head
    i = 1

    while cur and i < pos - 1:
        cur = cur.next
        i += 1

    if cur is None:
        return head

    new_node.next = cur.next
    new_node.prev = cur

    if cur.next:
        cur.next.prev = new_node

    cur.next = new_node
    return head
