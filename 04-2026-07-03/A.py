t = int(input())
for _ in range(t):
    a, b, c = map(int, input().split())
    v = [a, b, c]
    for _ in range(5):
        v.sort()
        v[0] += 1
    print(v[0] * v[1] * v[2])