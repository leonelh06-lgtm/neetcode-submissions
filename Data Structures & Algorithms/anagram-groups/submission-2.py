class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for word in strs:
            count = {letter: 0 for letter in word}
            for letter in word:
                count[letter] += 1
            key = tuple(sorted(count.items()))
            res[key].append(word);
        return list(res.values())
            
            



            