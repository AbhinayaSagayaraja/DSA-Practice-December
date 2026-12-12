# Design LRU Cache

## Approach
Use a dictionary to find nodes in O(1), and a doubly linked list to track recent use.
Keep the most recently used node near the head and evict the node near the tail.

## Complexity
- Time: O(1) for get and put
- Space: O(capacity)

## Edge case
When capacity is zero, every inserted item is immediately evicted.
