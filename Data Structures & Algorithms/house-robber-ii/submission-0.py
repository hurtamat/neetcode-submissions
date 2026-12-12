class Solution:
    def rob(self, nums: List[int]) -> int:
        amount = {}

        def dp(i: int, first: bool) -> int:
            if first:
                end = len(nums) -1
            else:
                end = len(nums)

            if i >= end:
                return 0
                
            if (i, first) in amount:
                return amount[(i, first)]

            rob = nums[i] + dp(i+2, first)
            skip = dp(i+1, first)

            amount[(i, first)] = max(rob, skip)
            return amount[(i, first)]
        if len(nums) == 1:
            return nums[0]
        return max(dp(1, False), dp(0, True))
