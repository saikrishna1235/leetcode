# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseEvenLengthGroups(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        group_size = 1
        while prev.next:
            curr = prev.next
            count = 0
            while curr and count < group_size:
                curr = curr.next
                count += 1
            if count % 2 == 0:
                group_prev = curr
                node = prev.next
                for _ in range(count):
                    next_node = node.next
                    node.next = group_prev
                    group_prev = node
                    node = next_node
                old_start = prev.next
                prev.next = group_prev
                prev = old_start
            else:
                for _ in range(count):
                    prev = prev.next
            group_size += 1
        return dummy.next