# LT : 455 You have a list of children with minimum cookie sizes they need (g), and a list of available cookie sizes (s). Each child can get at most one cookie, and a child is happy only if their cookie size is greater than or equal to their greed (s[j] >= g[i]).
# Find the maximum number of happy children you can satisfy.
# T.C = O(nlogn) + O(mlogm) + O(m)
# S.C = O(1)

g = [1,2,3]
s = [1,1]

g.sort()
s.sort()
L = R = cnt = 0
while L < len(g) and R < len(s):
    if(g[L] <= s[R]):
        cnt += 1
        L += 1
    R += 1
print(cnt)