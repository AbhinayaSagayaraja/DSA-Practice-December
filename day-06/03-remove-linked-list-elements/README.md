# Remove Linked List Elements

### Approach
Use a dummy node so that deleting the head is handled the same way as deleting any other node. Check the next node and skip it when its value matches the target.

### Complexity
- Time: O(n)
- Space: O(1)

### Edge case
The target value may appear at the head, at the tail, or in every node. All matching nodes must be removed.
