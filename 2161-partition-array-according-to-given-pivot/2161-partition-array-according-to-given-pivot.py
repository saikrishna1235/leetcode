from typing import List
class Solution:
  def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
    less = []
    greater = []
    pivot_count = 0
    for num in nums:
      if num < pivot:
        less.append(num)
      elif num > pivot:
        greater.append(num)
      else:
        pivot_count += 1
    return less + [pivot] * pivot_count + greater