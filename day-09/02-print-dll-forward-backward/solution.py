class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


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

    return head, tail


def printForward(head):
    cur = head
    ans = []

    while cur:
        ans.append(cur.data)
        cur = cur.next

    print(ans)


def printBackward(tail):
    cur = tail
    ans = []

    while cur:
        ans.append(cur.data)
        cur = cur.prev

    print(ans)


head, tail = buildList([10, 20, 30, 40])
printForward(head)
printBackward(tail)
