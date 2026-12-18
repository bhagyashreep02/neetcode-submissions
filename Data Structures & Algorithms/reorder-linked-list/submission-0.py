class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        # Step 1: Find the middle
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        temp1 = head
        temp2 = slow.next
        slow.next = None

        # Step 2: Reverse the second half
        prev = None
        curr = temp2

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        temp2 = prev

        # Step 3: Merge both halves alternately
        while temp2:
            next1 = temp1.next
            next2 = temp2.next

            temp1.next = temp2
            temp2.next = next1

            temp1 = next1
            temp2 = next2