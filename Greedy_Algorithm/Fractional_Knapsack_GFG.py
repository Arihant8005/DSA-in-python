# Given item values (val[]), weights (wt[]), and knapsack capacity, find the maximum total value you can carry. You can take fractions of items, and return the result as a double rounded to 6 decimal places.
# T.C = O(nlogn) + O(n)
# S.C = O(n)

val = [60, 100, 120]
wt = [10, 20, 30]
capacity = 50

arr = []
n = len(val)
for i in range(n):
    arr.append([val[i], wt[i]])
arr.sort(key = lambda x : x[0] / x[1], reverse = True) #lambda x takes each item (pair) in the array, where x[0] is the value (val) and x[1] is the weight (wt).
total = 0
for i in range(n):
    if(arr[i][1] <= capacity):
        total += arr[i][0]
        capacity -= arr[i][1]
    else:
        total += arr[i][0] / arr[i][1] * capacity
        break
print(total)