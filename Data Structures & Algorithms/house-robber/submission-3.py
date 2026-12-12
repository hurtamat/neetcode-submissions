class Solution:
    def rob(self, nums: List[int]) -> int:
        amount = {}

        def dp(i: int) -> int:
            if i + 1 >= len(nums):
                return nums[i]

            if i + 2 >= len(nums):
                return max(nums[i], nums[i+1])

            if i in amount:
                return amount[i]

            rob = nums[i] + dp(i+2)
            skip = dp(i+1)

            amount[i] = max(rob, skip)
            return amount[i]
        return dp(0)
        