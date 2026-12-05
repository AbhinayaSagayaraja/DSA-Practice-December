class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def addOne(head):
    if not head:
        return ListNode(1)

    prev = None
    cur = head

    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    head = prev
    cur = head
    carry = 1
    prev = None

    while cur and carry:
        s = cur.val + carry
        cur.val = s % 10
        carry = s // 10
        prev = cur
        cur = cur.next

    if carry:
        prev.next = ListNode(carry)

    prev = None
    cur = head

    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return prev


def build(arr):
    dummy = ListNode()
    cur = dummy

    for x in arr:
        cur.next = ListNode(x)
        cur = cur.next

    return dummy.next


def show(head):
    vals = []
    while head:
        vals.append(str(head.val))
        head = head.next
    print(" -> ".join(vals) if vals else "Empty")


head = build([1, 2, 9])
show(addOne(head))
