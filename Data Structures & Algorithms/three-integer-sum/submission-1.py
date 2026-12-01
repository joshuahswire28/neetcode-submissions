class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #store {key = value, value = i}

        result = set()
        dictionary = {}

        for i, num in enumerate(nums):
            dictionary[num] = i
        
        for i, num in enumerate(nums[0:-2]):
            for j in range(i + 1, len(nums) - 1):
                #core logic
                target = -(num + nums[j])
                if target in dictionary and dictionary[target] > j:
                    result.add(tuple(sorted([num, nums[j], target])))


        final = []
        for tup in result:
            final.append(list(tup))

        return final

                
