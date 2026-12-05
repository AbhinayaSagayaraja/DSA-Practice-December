# Merge Two Sorted Lists

### Approach
Use a dummy node and compare the current nodes of both lists. Attach the smaller node and move that pointer forward. At the end, attach the remaining list.

### Complexity
- Time: O(n + m)
- Space: O(1) extra space

### Edge case
One list can be empty. The other list should be returned as it is.
