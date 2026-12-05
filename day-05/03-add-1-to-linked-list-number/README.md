# Add 1 to a Linked List Number

### Approach
The digits are stored in forward order. Reverse the list, add 1 while handling carry, then reverse it again to restore the original order.

### Complexity
- Time: O(n)
- Space: O(1) extra space

### Edge case
When every digit is 9, a new node is needed. For example, 9 -> 9 becomes 1 -> 0 -> 0.
