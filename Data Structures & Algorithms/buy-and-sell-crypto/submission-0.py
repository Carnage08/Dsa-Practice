class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        A=0
        for i in range(len(prices)-1):
            j=i+1
            while j<len(prices):
                profit=prices[j]-prices[i]
                A = max(A,profit)
                j+=1
        return A