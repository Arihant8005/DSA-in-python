# Given a string s, find the length of the longest substring without duplicate characters.
# T.C = O(n^2)
# S.C = O(n)

s = "abcabcbb"
n = len(s)
maxi = 0
for i in range(n):
    my_set = set()
    for j in range(i, n):
        if(s[j] in my_set):
            break
        maxi = max(maxi, j-i+1)
        my_set.add(s[j])
print(maxi)