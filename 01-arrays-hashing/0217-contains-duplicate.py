"""
<LC #217>. <Contains Duplicate> — <Easy>
https://leetcode.com/problems/contains-duplicate/description/

Given an array of integers nums, return true if any value
has a duplicate in the array, otherwise return false.

---

Given an integer array nums, return true if any value 
appears at least twice in the array, and return false if 
every element is distinct.

Example 1:
    Input: nums = [1,2,3,1]
    Output: true
    Explanation:
    The element 1 occurs at the indices 0 and 3.
Example 2:
    Input: nums = [1,2,3,4]
    Output: false
    Explanation:
    All elements are distinct.

Constraints:
    1 <= nums.length <= 105
    -109 <= nums[i] <= 109

Time: O(n)   Space: O(n)
"""


class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
                
        s = set()

        # iterate through the list of numbers
        for num in nums:
            # return true if the current number is already in the set
            if num in s:
                return True
            s.add(num)
        return False 

        