# Linked List Cycle

## Approach
Use Floyd's slow and fast pointer technique.
Move slow by one node and fast by two nodes.
If they point to the same node, a cycle exists.
If fast reaches None, there is no cycle.

## Complexity
- Time: O(n)
- Space: O(1)

## Edge Case
An empty linked list has no cycle.
