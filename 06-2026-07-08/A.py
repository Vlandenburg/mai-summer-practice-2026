n, k = map(int, input().split())
a = list(map(int, input().split()))

ans = 0


def go(i, cnt, val):
    global ans
    if cnt == k:
        ans = max(ans, val)
        return
    if i == n or n - i < k - cnt:
        return
    go(i + 1, cnt + 1, val ^ a[i])
    go(i + 1, cnt, val)


go(0, 0, 0)
print(ans)