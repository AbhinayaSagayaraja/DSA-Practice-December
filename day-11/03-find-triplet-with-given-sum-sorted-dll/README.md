# Find Triplet with Given Sum in a Sorted Doubly Linked List

## Approach
Fix each node as the first value of the triplet.
For the remaining nodes, use two pointers from the left and right ends to find the required sum.

## Complexity
- Time: O(n²)
- Space: O(k) for the returned triplets

## Edge case
If the list has fewer than three nodes, return an empty list.
