def is_palindrome(head):
    if head is None:
        return True

    tail = head
    while tail.next:
        tail = tail.next

    left = head
    right = tail

    while left != right and left.prev != right:
        if left.data != right.data:
            return False

        left = left.next
        right = right.prev

    return True
