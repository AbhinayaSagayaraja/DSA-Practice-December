# Insert at Position in a Doubly Linked List

## Approach
Create a new node and move to the node just before the required position.
Connect the new node with its previous and next nodes, updating both links.

## Complexity
- Time: O(n)
- Space: O(1)

## Edge case
Inserting at position 1 makes the new node the head.
