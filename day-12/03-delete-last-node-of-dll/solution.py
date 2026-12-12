def delete_last(head, tail):
    if tail is None:
        return head, tail

    last = tail

    if last.prev:
        tail = last.prev
        tail.next = None
    else:
        head = None
        tail = None

    last.prev = None
    return head, tail
