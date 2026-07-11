n, k, m = map(int, input().split())

bad = [0] * (n + 1)
if m > 0:
    points = list(map(int, input().split()))
    for x in points:
        bad[x] = 1

dp = [0] * (n + 1)
dp[0] = 1

summa = 0
mod = 1000000007

for i in range(1, n + 1):
    summa = summa + dp[i - 1]
    summa = summa % mod
    
    if i - 1 - k >= 0:
        summa = summa - dp[i - 1 - k]
        summa = summa % mod
        
    if bad[i] == 0:
        dp[i] = summa
    else:
        dp[i] = 0

print(dp[n])