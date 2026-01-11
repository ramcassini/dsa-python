'''
1. Two Sum

Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.
'''
from typing import List


class Solution:
    def twoSum(self,nums:List[int],target:int) -> List[int] :
        n = len(nums);
        hashMap = {};
        for i in range(n):

            if (target-nums[i]) not in hashMap:
                hashMap[nums[i]] = i;
            else:
                # print([hashMap[nums[i]],i]);
                return [hashMap[target-nums[i]],i];

        # return [];

if __name__ == '__main__':
    sol = Solution().twoSum([2,7,11,15],9);
    print(sol);

# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
from typing import List


# class Solution:
#     # def main():
#     #     twoSum([2,3,4],5);
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         map = {};
#         for i in range(len(nums)):
#             data = target - nums[i];
#             if (data in map):
#                 return [map[data], i];
#
#             map[nums[i]] = i;
#
#
# if __name__ == "__main__":
#     print(Solution().twoSum([2, 3, 4], 5));

