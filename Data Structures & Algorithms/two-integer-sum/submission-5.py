class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}

        for i, n in enumerate(nums):
            c = target - n
            if c in count:
                return [count[c], i]
            count[n] = i


        

        