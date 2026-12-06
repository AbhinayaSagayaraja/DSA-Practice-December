# Remove Duplicates from Sorted List

### Approach
Since the list is sorted, duplicate values are next to each other. Compare each node with the next one and skip the next node when both values are equal.

### Complexity
- Time: O(n)
- Space: O(1)

### Edge case
An empty list or a list with only one node needs no changes.
