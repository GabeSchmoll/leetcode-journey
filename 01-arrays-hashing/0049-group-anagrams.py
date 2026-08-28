"""
<LC #49>. <Group Anagrams> — <Medium>
https://leetcode.com/problems/group-anagrams/description/

Given an array of strings, group by anagrams and return the 
array.  

---

Given an array of strings strs, group the anagrams 
together. You can return the answer in any order.

Example 1:
    Input: strs = ["eat","tea","tan","ate","nat","bat"]
    Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
    Explanation:
        There is no string in strs that can be rearranged to form "bat".
        The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
        The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.
Example 2:
    Input: strs = [""]
    Output: [[""]]

Constraints:
    1 <= strs.length <= 104
    0 <= strs[i].length <= 100
    strs[i] consists of lowercase English letters.

Time: O(n * k)   Space: O(n * k)
"""


class Solution(object):
    def groupAnagrams1(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        groupedWords = {}

        # compute the key for each anagram 
        def computeTuple(word):
            key = [0] * 26
            for letter in word:
                # find the index by subtracting Unicodes (e.g. 'c' #99 - 'a' #99 = 2 (2nd index))
                key[ord(letter) - ord('a')] += 1
            return tuple(key)
        
        for word in strs:
            key = computeTuple(word)
            # add words to array using anagram key (create and add if not existent)
            groupedWords.setdefault(key, []).append(word)

        return list(groupedWords.values())


    def groupAnagrams2(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        groupedWords = {}

        # uses sorted() function to create a key instead of "computeTuple"
        for word in strs:
            key = "".join(sorted(word))
            groupedWords.setdefault(key, []).append(word)
        
        return list(groupedWords.values())




