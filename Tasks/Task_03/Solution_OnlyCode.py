n, k = map(int, input().split())
platforms = list(map(int, input().split()))

allowed = [False] * (n + 1)
allowed[0] = True
allowed[n] = True

for p in platforms:
    allowed[p] = True

INF = 10**9
dp = [INF] * (n + 1)
dp[n] = 0

for x in range(n - 1, -1, -1):
    if not allowed[x]:
        continue

    if x + 1 <= n and allowed[x + 1]:
        dp[x] = min(dp[x], dp[x + 1] + 1)

    if x + 2 <= n and allowed[x + 2]:
        dp[x] = min(dp[x], dp[x + 2] + 1)

if dp[0] == INF:
    print(-1)
else:
    ans = []
    x = 0

    while x < n:
        if x + 1 <= n and allowed[x + 1] and dp[x] == dp[x + 1] + 1:
            ans.append('1')
            x += 1
        else:
            ans.append('2')
            x += 2

    print(dp[0])
    print(''.join(ans))
