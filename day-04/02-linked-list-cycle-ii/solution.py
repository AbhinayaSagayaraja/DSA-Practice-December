class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def detect_cycle(head):
    slow = head
    fast = head

    # First, find whether the pointers meet.
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            break
    else:
        return None

    # Move one pointer to the head.
    # Move both pointers one step at a time.
    slow = head

    while slow is not fast:
        slow = slow.next
        fast = fast.next

    return slow


# Create: 3 -> 2 -> 0 -> -4
#              ^         |
#              |_________|
head = Node(3)
cycle_start = Node(2)
third = Node(0)
fourth = Node(-4)

head.next = cycle_start
cycle_start.next = third
third.next = fourth
fourth.next = cycle_start

start = detect_cycle(head)

if start is not None:
    print("Cycle starts at node:", start.val)
else:
    print("No cycle")

# Test a list without a cycle
head2 = Node(1)
head2.next = Node(2)

start2 = detect_cycle(head2)
print("Cycle start:", start2)
