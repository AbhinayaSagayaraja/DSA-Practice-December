# Add Two Numbers

### Approach
The digits are stored in reverse order. Add matching digits along with the carry, store the last digit in a new node, and continue until both lists and the carry are finished.

### Complexity
- Time: O(max(n, m))
- Space: O(max(n, m)) for the result list

### Edge case
The final addition can leave an extra carry. For example, 9 -> 9 plus 1 -> 0 gives 0 -> 0 -> 1.
