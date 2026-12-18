# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        cur1 = l1.next
        cur2 = l2.next
        res = ListNode((l1.val+l2.val)%10)
        res_cur = res
        carry = (l1.val+l2.val) // 10
        while cur1 and cur2:
            cur_sum = cur1.val + cur2.val + carry 
            carry = cur_sum // 10
            res_cur.next = ListNode(cur_sum % 10)
            cur1 = cur1.next
            cur2 = cur2.next
            res_cur = res_cur.next
        while cur1:
            cur_sum = cur1.val+carry
            carry = cur_sum // 10
            res_cur.next = ListNode(cur_sum%10)
            cur1 = cur1.next
            res_cur = res_cur.next
        while cur2:
            cur_sum = cur1.val+carry
            carry = cur_sum // 10
            res_cur.next = ListNode(cur_sum%10)
            cur2 = cur2.next
            res_cur = res_cur.next
        if carry:
            res_cur.next = ListNode(carry)
        return res