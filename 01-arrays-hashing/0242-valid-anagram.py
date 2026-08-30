"""
<LC #242>. <Valid Anagram> — <Easy>
https://leetcode.com/problems/valid-anagram/description/

Given two strings s and t, return true if both strings have 
the same amount of each character, and false otherwise.

---

Given two strings s and t, return true if t is an anagram 
of s, and false otherwise.

Example 1:
    Input: s = "anagram", t = "nagaram"
    Output: true

Example 2:
    Input: s = "rat", t = "car"
    Output: false

Constraints:
    1 <= s.length, t.length <= 5 * 104
    s and t consist of lowercase English letters.

Time: O(n)   Space: O(1)
"""

class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        countS = {}
        countT = {}

        # if the lengths are not equal it cannot be an anagram
        if len(s) != len(t): return False 
        
        # iterate through the strings and count the amount of each letter
        for letter in s:
            countS[letter] = countS.get(letter, 0) + 1
        for letter in t:
            countT[letter] = countT.get(letter, 0) + 1
        return countS == countT

