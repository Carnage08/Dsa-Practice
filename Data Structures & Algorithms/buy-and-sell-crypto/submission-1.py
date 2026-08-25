class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        for i in range(0,len(prices)):
            for j in range(i+1,len(prices)):
                max=prices[j]-prices[i]
                if profit<max:
                    profit=max
        return profit