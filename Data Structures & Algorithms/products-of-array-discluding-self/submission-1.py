class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        zeros = 0
        mult = 1
        for num in nums:
            if num == 0:
                zeros += 1
                continue
            mult *= num
 
        
        for num in nums:
            if zeros > 1:
                result.append(0)
            elif zeros == 1:
                if num == 0:
                    result.append(mult)
                else:
                    result.append(0)
            else:
                result.append(mult // num)
                

        return result

            
