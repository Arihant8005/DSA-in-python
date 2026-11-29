# Given an integer n representing a target value and an infinite supply of coins of denominations 1, 2, 5, and 10, find the minimum number of coins required to make the value n.
# T.C = O(n)
# S.C = O(1)

n = 39

arr = [1, 2, 5, 10]
total = 0
i = 3
while n:
    total += n // arr[i]
    n %= arr[i]
    i -= 1
print(total)

# n = 47
# arr = [1,2,5,10,20,50,100,200,500,2000]

# result = []
# length = len(arr)
# for i in range(n-1, -1, -1):
#     while(N >= arr[i]):
#         result.append(arr[i])
#         n -= arr[i]
# print(result)