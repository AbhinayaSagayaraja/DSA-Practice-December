# Delete Last Node of DLL

## Approach
Use the tail pointer to access the last node directly.
Move the tail to the previous node and set its next pointer to None.

## Complexity
- Time: O(1)
- Space: O(1)

## Edge case
If the list has one node, both head and tail become None.
