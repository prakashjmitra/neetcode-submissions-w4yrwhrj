class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for word in strs:
            wordlist = [0] * 26
            for letter in word:
                wordlist[ord(letter) - ord('a')] += 1
            res[tuple(wordlist)].append(word)
        return list(res.values())


