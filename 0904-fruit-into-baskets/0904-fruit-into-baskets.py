from collections import defaultdict
from typing import List


class Solution:

  def totalFruit(self, fruits: List[int]) -> int:
    basket = defaultdict(int)
    left = 0
    max_fruits = 0

    for right, fruit in enumerate(fruits):
      basket[fruit] += 1

      # Shrink the window from the left until we have at most 2 fruit types
      while len(basket) > 2:
        left_fruit = fruits[left]
        basket[left_fruit] -= 1
        if basket[left_fruit] == 0:
          del basket[left_fruit]
        left += 1

      max_fruits = max(max_fruits, right - left + 1)

    return max_fruits
