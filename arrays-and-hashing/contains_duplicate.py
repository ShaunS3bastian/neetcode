# Problem: https://neetcode.io/problems/duplicate-integer
# Approach: Thought through the brute force solution and then formulate the logic to get n*(n-1) and [n*(n-1)]/2 formulas. Then enhanced it with the approach of using a set() called seen and storing values in that set. A set always stores a unique value and associates a hash value to the stored values for easier lookup. Every value is found in the list is looked up in the set and if it does not exist it is added to keep track or the values and if it exists then it means that value was already found so it is a duplicate.
# Time: O(n)
# Space: O(n)
# What tripped me up: My knowledge of the syntax needs work as I was unable to think of the set() data type. 
from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for number in nums:
            if number in seen:
                return True
            else:
                seen.add(number)
        return False
