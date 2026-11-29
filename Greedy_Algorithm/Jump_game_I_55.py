# You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.
# Return true if you can reach the last index, or false otherwise.
# T.C = O(n)
# S.C = O(1)

def canJump(self, nums: list[int]) -> bool:
    max_idx = 0
    n = len(nums)
    for i in range(n):
        if(i > max_idx):
            return False
        max_idx = max(max_idx, nums[i] + i)
    return True