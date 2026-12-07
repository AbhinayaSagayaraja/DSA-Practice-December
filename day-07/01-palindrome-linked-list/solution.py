class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def isPalindrome(head):
    if head is None or head.next is None:
        return True

    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    prev = None
    cur = slow

    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    left = head
    right = prev
    ans = True

    while right:
        if left.val != right.val:
            ans = False
            break
        left = left.next
        right = right.next

    cur = prev
    prev = None

    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt

    return ans


def buildList(nums):
    dummy = ListNode()
    cur = dummy
    for num in nums:
        cur.next = ListNode(num)
        cur = cur.next
    return dummy.next


head = buildList([1, 2, 2, 1])
print(isPalindrome(head))
