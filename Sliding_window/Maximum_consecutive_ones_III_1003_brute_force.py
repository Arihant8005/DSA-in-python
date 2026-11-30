# Given a binary array nums and an integer k, return the maximum number of consecutive 1's in the array if you can flip at most k 0's.
# T.C = O(n^2)
# S.C = O(1)

nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2
n = len(nums)
maxi = 0
for i in range(n):
    zeroes = 0
    for j in range(i, n):
        if(nums[j] == 0):
            zeroes += 1
        if(zeroes > k):
            break
        maxi = max(maxi, j - i + 1)
print(maxi)