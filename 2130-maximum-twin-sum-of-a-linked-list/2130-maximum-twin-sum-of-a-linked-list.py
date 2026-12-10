# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        l=[]
        temp = head
        while temp:
            l.append(temp)
            temp=temp.next
        left = 0
        right = len(l)-1
        sum=0
        ans=0
        while left<right:
            sum = l[left].val+l[right].val
            ans=max(sum,ans)
            left+=1
            right-=1
        return ans