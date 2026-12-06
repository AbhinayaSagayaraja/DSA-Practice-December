# Remove Duplicates from Sorted List II

### Approach
Use a dummy node before the head. When a repeated value is found, skip every node with that value. Keep only values that appear once.

### Complexity
- Time: O(n)
- Space: O(1)

### Edge case
If all nodes have the same value, every node must be removed and the result is an empty list.
