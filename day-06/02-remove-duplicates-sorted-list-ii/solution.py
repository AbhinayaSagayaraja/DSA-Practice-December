class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def deleteDuplicates(head):
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    cur = head

    while cur:
        if cur.next and cur.val == cur.next.val:
            val = cur.val

            while cur and cur.val == val:
                cur = cur.next

            prev.next = cur
        else:
            prev = cur
            cur = cur.next

    return dummy.next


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


head = build([1, 2, 3, 3, 4, 4, 5])
show(deleteDuplicates(head))
