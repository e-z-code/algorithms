import sys
INF = float('inf')


# 1. TO GET THE INPUT

swimmer_cnt, lane_cnt = map(int, sys.stdin.readline().split())
speeds = list(map(int, sys.stdin.readline().split()))

temp = []
for idx in range(swimmer_cnt):
    temp.append((speeds[idx], idx))

speeds = temp
speeds.sort()


# 2. TO SOLVE THE MAXIMUM SPEED - CHT + DP
# dp[i][j] = Max speed sum when assigning j swimmers within i lanes.

dp = [[0 for j in range(swimmer_cnt)] for i in range(lane_cnt)]
prev = [[INF for j in range(swimmer_cnt)] for i in range(lane_cnt)]

for i in range(lane_cnt):

    stack = []
    ptr = 0

    for j in range(swimmer_cnt):
        if i <= j:
            if i == 0:
                dp[i][j] = speeds[0][0] * (j+1)
            else:

                if stack and speeds[j][0] == stack[-1][0]:
                    if stack[-1][1] < dp[i-1][j-1] - speeds[j][0] * (j-1):
                        stack[-1] = (stack[-1][0], dp[i-1][j-1] - speeds[j][0] * (j-1), j-1)
                else:
                    stack.append((speeds[j][0], dp[i-1][j-1] - speeds[j][0] * (j-1), j-1))

                while len(stack) >= 3:
                    a1, b1, idx1 = stack[-3]
                    a2, b2, idx2 = stack[-2]
                    a3, b3, idx3 = stack[-1]
                    if (b1 - b2) * (a3 - a2) >= (b2 - b3) * (a2 - a1):
                        to_save = stack.pop()
                        stack.pop()
                        if ptr == len(stack):
                            ptr -= 1
                        stack.append(to_save)
                    else:
                        break

                while ptr + 1 < len(stack):
                    a1, b1, idx1 = stack[ptr]
                    a2, b2, idx2 = stack[ptr+1]
                    if (b1 - b2) < (a2 - a1) * j:
                        ptr += 1
                    else:
                        break

                dp[i][j] = stack[ptr][0] * j + stack[ptr][1]
                prev[i][j] = stack[ptr][2]

print(dp[-1][-1] / swimmer_cnt)


# 3. TO SOLVE THE PROBLEM - BACKTRACKING

ans = [INF for swimmer in range(swimmer_cnt)]

now_lane = lane_cnt - 1
now_swimmer = swimmer_cnt - 1
while prev[now_lane][now_swimmer] != INF:
    for idx in range(prev[now_lane][now_swimmer] + 1, now_swimmer + 1):
        ans[speeds[idx][1]] = now_lane + 1
    now_swimmer = prev[now_lane][now_swimmer]
    now_lane -= 1
for idx in range(swimmer_cnt):
    if ans[idx] == INF:
        ans[idx] = 1

print(" ".join(map(str, ans)))
