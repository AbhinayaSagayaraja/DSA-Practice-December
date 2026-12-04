# Linked List Cycle II

## Approach
First use slow and fast pointers to detect a meeting inside the cycle.
After they meet, move slow back to the head.
Move both pointers one step at a time.
The node where they meet again is the starting node of the cycle.

## Complexity
- Time: O(n)
- Space: O(1)

## Edge Case
A linked list with no cycle must return None.
