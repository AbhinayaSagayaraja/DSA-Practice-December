class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def deleteNthFromEnd(head, n):
    if head is None or n <= 0:
        return head

    fast = head
    for _ in range(n):
        if fast is None:
            return head
        fast = fast.next

    if fast is None:
        newHead = head.next
        if newHead:
            newHead.prev = None
        return newHead

    slow = head

    while fast:
        fast = fast.next
        slow = slow.next

    node = slow
    node.prev.next = node.next

    if node.next:
        node.next.prev = node.prev

    return head


def buildList(nums):
    head = None
    tail = None

    for num in nums:
        node = Node(num)

        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            node.prev = tail
            tail = node

    return head


def showList(head):
    cur = head
    ans = []

    while cur:
        ans.append(cur.data)
        cur = cur.next

    print(ans)


head = buildList([1, 2, 3, 4, 5])
head = deleteNthFromEnd(head, 2)
showList(head)
