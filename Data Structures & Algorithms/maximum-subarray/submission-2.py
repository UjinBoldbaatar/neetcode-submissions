class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        total = nums[0]
        ans = nums[0]
        for num in nums[1:]:
            if total < 0:
                total = 0
            total += num
            ans = max(ans, total)
        return ans