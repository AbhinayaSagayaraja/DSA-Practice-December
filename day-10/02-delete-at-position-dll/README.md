# Delete at Position in a Doubly Linked List

## Approach
Move to the node at the given 1-based position.
Join its previous and next nodes, and update the head when the first node is deleted.

## Complexity
- Time: O(n)
- Space: O(1)

## Edge case
Deleting the head updates the new head's `prev` pointer to `None`.
