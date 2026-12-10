class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def delete_at_pos(head, pos):
    if head is None or pos < 1:
        return head

    cur = head
    i = 1

    while cur and i < pos:
        cur = cur.next
        i += 1

    if cur is None:
        return head

    if cur.prev:
        cur.prev.next = cur.next
    else:
        head = cur.next

    if cur.next:
        cur.next.prev = cur.prev

    return head
