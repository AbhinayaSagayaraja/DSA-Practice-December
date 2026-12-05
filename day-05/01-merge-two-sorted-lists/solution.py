class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def mergeTwoLists(list1, list2):
    dummy = ListNode()
    cur = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            cur.next = list1
            list1 = list1.next
        else:
            cur.next = list2
            list2 = list2.next
        cur = cur.next

    if list1:
        cur.next = list1
    else:
        cur.next = list2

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


a = build([1, 2, 4])
b = build([1, 3, 4])

show(mergeTwoLists(a, b))
