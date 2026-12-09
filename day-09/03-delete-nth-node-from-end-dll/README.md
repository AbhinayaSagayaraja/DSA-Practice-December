# Delete Nth Node from End of DLL

- Move a fast pointer n nodes ahead, then move fast and slow together.
- Delete the slow node by updating both neighboring links. Handle deleting the head separately.

**Time Complexity:** O(n)  
**Space Complexity:** O(1)

**Edge Case:** If n is larger than the list length, leave the list unchanged.
