class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sub = 0
        found = {}

        for word in strs:
            current = "".join(sorted(word))

            if current in found:
                found[current].append(word)
            else:
                found[current] = [word]

        return list(found.values())




