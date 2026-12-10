def delete_node(node):
    if node is None or node.next is None:
        return

    nxt = node.next
    node.data = nxt.data
    node.next = nxt.next

    if node.next:
        node.next.prev = node.prev
