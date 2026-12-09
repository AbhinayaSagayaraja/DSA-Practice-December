class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def reverseDLL(head):
    cur = head
    newHead = None

    while cur:
        nxt = cur.next
        cur.next = cur.prev
        cur.prev = nxt
        newHead = cur
        cur = nxt

    return newHead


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


head = buildList([1, 2, 3, 4])
head = reverseDLL(head)
showList(head)
