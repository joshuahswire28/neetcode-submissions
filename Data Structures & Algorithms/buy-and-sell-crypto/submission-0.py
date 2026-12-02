class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        best = 0
            
        smallest = prices[0]
        
        for price in prices:

            profit = price - smallest

            if profit > best:
                best = profit
            elif price < smallest:
                smallest = price

        return best
        


        





