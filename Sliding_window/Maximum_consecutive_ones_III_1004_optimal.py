# Given a binary array nums and an integer k, return the maximum number of consecutive 1's in the array if you can flip at most k 0's.
# T.C = O(n)
# S.C = O(1)

nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2
n = len(nums)
maxi = 0
left = right = zeroes = 0
while(right < n):
    if(nums[right] == 0):
        zeroes += 1
    if(zeroes > k):
        if(nums[left] == 0):
            zeroes -= 1
        left += 1
    if(zeroes <= k):
        maxi = max(maxi, right - left + 1)
    right += 1
print(maxi)