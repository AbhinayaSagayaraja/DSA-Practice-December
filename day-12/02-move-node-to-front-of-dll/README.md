# Move a Node to Front of DLL

## Approach
If the node is already the head, no change is needed.
Otherwise detach it from its current position, then connect it before the old head.

## Complexity
- Time: O(1)
- Space: O(1)

## Edge case
If the list is empty or the node is already the head, return the head unchanged.
