class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        # -2 -3
        total = 0
        print('inf')
        ans = float('-inf')
        for num in nums:
            total += num
            # 2 3 -10 6
            ans = max(ans, total)
            if total < 0:
                total = 0
        return ans