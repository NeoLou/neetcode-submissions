class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy_price = float('inf')
        potential_buy_price = float('inf')
        buy_date = float('inf')
        sell_price = -float('inf')
        sell_pdate = float('inf')
        cur_profit = -float('inf')
        sold = False
        for i in range(len(prices)):
            if prices[i] < buy_price:
                if sold:
                    if prices[i] < potential_buy_price:
                        potential_buy_price = prices[i]
                        potential_buy_date = i
                else:
                    buy_price = prices[i]
                    buy_date = i
            else:
                if not sold:
                    if prices[i] > buy_price:
                        sell_price = prices[i]
                        sell_date = i
                        cur_profit = sell_price - buy_price
                        sold = True
                if prices[i] - buy_price > cur_profit:
                    sell_price = prices[i]
                    sell_date = i
                    cur_profit = sell_price - buy_price
                elif prices[i] - potential_buy_price > cur_profit:
                    sell_price = prices[i]
                    sell_date = i
                    buy_price = potential_buy_price
                    buy_date = i
                    potential_buy_price = float('inf')
                    cur_profit = sell_price - buy_price
        if not sold:
            return 0
        return sell_price - buy_price

        