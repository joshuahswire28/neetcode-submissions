class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1
        

        sortCount = sorted(counts, key = counts.get, reverse = True)
        
        result = []
        for top in sortCount[0:k]:
            result.append(top)
        return result


