class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # buy = float('inf')
        # sell = float('-inf')
        # profit = 0
        # for i in range(len(prices)):
        #     if buy>prices[i]:
        #         buy = prices[i]
        #         sell = float('-inf')
        #         continue
        #     if sell<prices[i]:
        #         sell = prices[i]
        #     if profit < (sell - buy):
        #         profit = (sell - buy)
        # return profit

        ans = 0
        min_price = float('inf')
        for i in range(len(prices)):
            min_price = min(min_price, prices[i])
            ans = max(ans, prices[i]-min_price)
        return ans

        