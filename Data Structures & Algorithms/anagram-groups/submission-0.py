class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_sets = {}
        for i in strs: 
            alphabet_i = str(sorted(i))
            if alphabet_i in anagram_sets.keys():
                anagram_sets[alphabet_i].append(i)
            else:
                anagram_sets[alphabet_i] = [i]
        return list(anagram_sets.values())