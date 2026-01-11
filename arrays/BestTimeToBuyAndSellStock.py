from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0;
        buyIndex=0;
        for i in range(1,len(prices)):
            if(prices[buyIndex]<prices[i]):
                profit=prices[i]-prices[buyIndex];
                if(maxProfit<profit):
                    maxProfit=profit;
            else:
                buyIndex=i
        return maxProfit;
if __name__ == '__main__':
    print(Solution().maxProfit([7,1,5,3,6,4]));
    print(Solution().maxProfit([7,6,4,3,1]));




