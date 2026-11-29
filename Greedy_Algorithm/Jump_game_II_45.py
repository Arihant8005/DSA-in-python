# You start at index 0 of an integer array nums, where each value nums[i] is the maximum steps you can jump forward from that index.
# Return the minimum number of jumps needed to reach the last index (n - 1). Reaching the end is always guaranteed.

# T.C = O(n)
# S.C = O(1)

def jump(self, nums: list[int]) -> int:
    n = len(nums)
    min_jump = 0
    left = right = 0
    while right < n - 1:
        far = 0
        for i in range(left, right + 1):
            far = max(far, nums[i] + i)
        left = right + 1
        right = far
        min_jump += 1
    return min_jump

# nums = [2,3,1,1,4]