# Delete Node Given Only Its Pointer

## Approach
Copy the next node's data into the given node, then skip the next node.
Update the following node's `prev` pointer to keep the doubly linked list connected.

## Complexity
- Time: O(1)
- Space: O(1)

## Edge case
This method cannot delete the tail node because it has no next node.
