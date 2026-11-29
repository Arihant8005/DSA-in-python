# Given start[] and finish[] times of activities, find the maximum number of non-overlapping activities one person can do. The next activity must start strictly after the previous one finishes (start[j] > finish[i]).
# T.C = O(nlogn) + O(n)
# S.C = O(1)

start = [1, 3, 0, 5, 8, 5]
finish = [2, 4, 6, 7, 9, 9]

activities = sorted(zip(start, finish), key = lambda x : x[1])
count = 0
last_finish_time = -1
for s, f in activities:
    if(s > last_finish_time):
        count += 1
        last_finish_time = f
print(count)