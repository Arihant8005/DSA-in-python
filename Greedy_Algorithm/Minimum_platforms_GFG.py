# Given arrival (arr[]) and departure (dep[]) times of trains on the same day in 24-hour HHMM format, find the minimum number of platforms needed so no train waits. If a train arrives before or at the exact same time another departs (arr[i] <= dep[j]), an extra platform is required.
# T.C = O(nlogn)
# S.C = O(1)

arr = [900, 940, 950, 1100, 1500, 1800]
dep = [910, 1200, 1120, 1130, 1900, 2000]

arr.sort()
dep.sort()
n = len(arr)
i = j = cnt = platform = 0
while i < n and j < n:
    if(arr[i] <= dep[j]):
        cnt += 1
        i += 1
    else:
        cnt -= 1
        j += 1
    platform = max(platform, cnt)
print(platform)