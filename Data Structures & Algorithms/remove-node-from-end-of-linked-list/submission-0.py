class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode],
                         n: int) -> Optional[ListNode]:
        k = 0
        temp = head

        # Calculate length
        while temp:
            k += 1
            temp = temp.next

        # Handle deletion of the first node
        if k == n:
            return head.next

        temp = head
        count = 0

        # Reach the node before the target
        while count < k - n - 1:
            temp = temp.next
            count += 1

        temp.next = temp.next.next

        return head