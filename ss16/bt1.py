#https://leetcode.com/problems/find-most-frequent-vowel-and-consonant/description/
class Solution:
    def maxFreqSum(self, s: str) -> int:
        n = {k:0 for k in s}

        max_vow = 0
        max_conso = 0

        for i in s:
            n[i] += 1
        for i in s:
            if i in "aeiou":
                max_vow = n[i] if n[i] > max_vow else max_vow
        for i in s:
            if i not in "aeiou":
                max_conso = n[i] if n[i] > max_conso else max_conso

        return max_vow + max_conso        
