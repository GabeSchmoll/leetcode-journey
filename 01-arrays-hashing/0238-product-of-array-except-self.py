"""
<LC #238>. <Product of Array Except Self> — <Medium>
https://leetcode.com/problems/product-of-array-except-self/description/

Given an array of integers, return an array where each 
output index is the product of its left factor and right factor 

---

Given an integer array nums, return an array answer such
that answer[i] is equal to the product of all the elements
of nums except nums[i].

The product of any prefix or suffix of nums is guaranteed to
 fit in a 32-bit integer.

You must write an algorithm that runs in O(n) time and without
 using the division operation.

Example 1:
    Input: nums = [1,2,3,4]
    Output: [24,12,8,6]

Example 2:
    Input: nums = [-1,1,0,-3,3]
    Output: [0,0,9,0,0]
 
Constraints:
    2 <= nums.length <= 105
    -30 <= nums[i] <= 30
    The input is generated such that answer[i] is guaranteed to fit in a 32-bit integer.

Time: O(n)   Space: O(n)
"""


class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer = [1] * (len(nums))

        # add the left side factors to the answer array 
        left = 1
        for i in range(len(nums)): 
            answer[i] = left
            left *= nums[i]

        # multiple the right side factors to their respective left factors to create the final products
        right = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= right 
            right *= nums[i]
        
        return answer
        