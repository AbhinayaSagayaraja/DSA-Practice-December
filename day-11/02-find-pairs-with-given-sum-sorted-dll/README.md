# Find Pairs with Given Sum in a Sorted Doubly Linked List

## Approach
Use one pointer at the head and another at the tail.
Move the left pointer forward when the sum is small, and the right pointer backward when it is large.

## Complexity
- Time: O(n)
- Space: O(k) for the returned pairs

## Edge case
If no pair adds up to the target, return an empty list.
