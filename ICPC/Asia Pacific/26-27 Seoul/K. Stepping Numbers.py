import sys
from heapq import heappush, heappop


# 1. TO GET ALL STEPPING NUMBERS WITHIN CONSTRAINTS

step_nums = []

heap = [num for num in range(1, 10)]

while len(step_nums) < 100000:

    now_num = heappop(heap)
    step_nums.append(now_num)

    if now_num % 10 != 0:
        heappush(heap, now_num * 10 + now_num % 10 - 1)
    if now_num % 10 != 9:
        heappush(heap, now_num * 10 + now_num % 10 + 1)


# 2. TO SOLVE THE PROBLEM

idx = int(sys.stdin.readline()) - 1
print(step_nums[idx])