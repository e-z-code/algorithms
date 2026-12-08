import sys
from heapq import heappush, heappop


# 1. TO GET THE INPUT

device_cnt = int(sys.stdin.readline())
thresholds = list(map(int, sys.stdin.readline().split()))
costs = list(map(int, sys.stdin.readline().split()))


# 2. TO SOLVE THE PROBLEM
# Think in reverse order.
# Device with the threshold T must be processed within first N-T jobs.

devices = []
for idx in range(device_cnt):
    devices.append((device_cnt-thresholds[idx], costs[idx]))
devices.sort()

ans = 0

heap = []
for deadline, cost in devices:
    heappush(heap, cost)
    if deadline < len(heap):
        best_cost = heappop(heap)
        ans += best_cost

print(ans)