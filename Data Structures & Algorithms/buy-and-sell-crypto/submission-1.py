class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        rich = 0
        current_buy = prices[0]

        for sell in prices:
            rich = max(rich, sell - current_buy)
            current_buy = min(current_buy, sell)
            # print(f"rich: {rich} | current_buy: {current_buy} | sell: {sell}")
        
        return rich
