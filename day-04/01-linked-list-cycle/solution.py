class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def has_cycle(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False


# Test 1: Linked list with a cycle
head = Node(3)
second = Node(2)
third = Node(0)
fourth = Node(-4)

head.next = second
second.next = third
third.next = fourth
fourth.next = second

print("Has cycle:", has_cycle(head))

# Test 2: Linked list without a cycle
head2 = Node(1)
head2.next = Node(2)

print("Has cycle:", has_cycle(head2))

# Test 3: Empty linked list
print("Has cycle:", has_cycle(None))
