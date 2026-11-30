# Given a string s, find the length of the longest substring without duplicate characters.
# T.C = O(n)
# S.C = O(n)

s = "abcabcbb"
n = len(s)
maxi = 0
left = 0
right = 0
my_dict = {}
while right < n:
    if(s[right] in my_dict):
        left = max(left, my_dict[s[right]] + 1)

    maxi = max(maxi, right - left + 1)
    my_dict[s[right]] = right
    right += 1
print(maxi)