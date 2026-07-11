n = int(input())

grid = []
for _ in range(n):
    row = list(map(int, input().split()))
    grid.append(row)

for r in range(n - 2, -1, -1):
    for c in range(r + 1):
        grid[r][c] += max(grid[r + 1][c], grid[r + 1][c + 1])

print(grid[0][0])