# Happy Number

## Approach
Repeatedly replace a number with the sum of the squares of its digits.
Use slow and fast pointers to detect a repeating cycle.
If the fast pointer reaches 1, the number is happy.
If both pointers meet before reaching 1, the process is stuck in a cycle.

## Complexity
- Time: O(log n) per digit-sum operation; O(log n) distinct states are typically visited before reaching 1 or repeating.
- Space: O(1)

## Edge Case
The number 1 is already a happy number.
Non-positive inputs return False in this implementation.
