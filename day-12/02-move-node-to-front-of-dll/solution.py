def move_to_front(head, node):
    if head is None or node is None or head == node:
        return head

    if node.prev:
        node.prev.next = node.next

    if node.next:
        node.next.prev = node.prev

    node.prev = None
    node.next = head
    head.prev = node

    return node
