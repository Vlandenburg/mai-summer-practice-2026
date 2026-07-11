import sys

input_data = sys.stdin.read().split()
if input_data:
    s = input_data[0]
    t = input_data[1]
    
    double_t = t + t
    ans = double_t.find(s)
    
    if ans < len(s):
        print(ans)
    else:
        print(-1)