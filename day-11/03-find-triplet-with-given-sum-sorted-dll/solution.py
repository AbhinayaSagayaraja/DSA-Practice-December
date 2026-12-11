def find_triplets(head, target):
    if head is None:
        return []

    tail = head
    while tail.next:
        tail = tail.next

    ans = []
    cur = head

    while cur and cur.next and cur.next.next:
        left = cur.next
        right = tail

        while left != right and left.prev != right:
            total = cur.data + left.data + right.data

            if total == target:
                ans.append((cur.data, left.data, right.data))
                left = left.next
                right = right.prev
            elif total < target:
                left = left.next
            else:
                right = right.prev

        cur = cur.next

    return ans
