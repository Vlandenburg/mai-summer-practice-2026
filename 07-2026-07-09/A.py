import sys

data = sys.stdin.read().split()
if data:
    t = int(data[0])
    for i in range(t):
        n = int(data[3 * i + 1])
        a = int(data[3 * i + 2])
        b = int(data[3 * i + 3])
        print(min(n * a, (n // 2) * b + (n % 2) * a))