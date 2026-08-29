"""
<LC #347>. <Top K Frequent Elements> — <Medium>
https://leetcode.com/problems/top-k-frequent-elements/description/

Given an array of integers nums and an integer k, return 
the k most frequent values. 

---

Given an integer array nums and an integer k, return 
the k most frequent elements. You may return the answer 
in any order.

Example 1:
    Input: nums = [1,1,1,2,2,3], k = 2
    Output: [1,2]

Example 2:
    Input: nums = [1], k = 1
    Output: [1]

Example 3:
    Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
    Output: [1,2]

Constraints:
    1 <= nums.length <= 105
    -104 <= nums[i] <= 104
    k is in the range [1, the number of unique elements 
    in the array].
    It is guaranteed that the answer is unique.

Time: O(nlogn)   Space: O(n)
"""


class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """

        numFrequency = {}

        # count the frequency of each number in the array 
        for num in nums:
            numFrequency[num] = numFrequency.setdefault(num, 0) + 1

        # sort the frequency dictionary by most frequent numbers
        counts = sorted(numFrequency.items(), key=lambda pair:pair[1], reverse=True)

        # slice the array to only include the top k most frequent numbers
        counts = counts[:k]
        result = []
        for num, count in counts:
            result.append(num)
        return result