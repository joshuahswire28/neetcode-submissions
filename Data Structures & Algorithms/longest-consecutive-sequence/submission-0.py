class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        current = 0
        longest = 0

        seen = set()
        for num in nums:
            if num not in seen:
                seen.add(num)

            
        for num in nums:
            if num-1 not in seen:
                current = 1
                i = 1
                while num + i in seen:
                    i += 1
                    current += 1



                if current > longest:
                    longest = current
                

        return longest
        

