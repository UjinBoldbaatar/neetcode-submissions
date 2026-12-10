class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_n = prices[0]
        max_n = prices[0]
        output = 0

        for i in prices:
            if i > max_n:
                max_n = i
                if max_n - min_n > output:
                    output = max_n - min_n
            if i < min_n:
                min_n = i
                max_n = i
        return output
            
