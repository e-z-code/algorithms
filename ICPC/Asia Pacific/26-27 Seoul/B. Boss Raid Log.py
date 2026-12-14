import sys
INF = float('inf')


# 1. TO GET THE INPUT

type_cnt, pattern_length, arr_length, min_dist = map(int, sys.stdin.readline().split())

pattern = list(map(int, sys.stdin.readline().split()))
arr = list(map(int, sys.stdin.readline().split()))


# 2. TO GET THE LEFTMOST AND RIGHTMOST POSSIBLE SOLUTION

leftmost = [INF for idx in range(pattern_length)]

pattern_idx, arr_idx = 0, 0
while pattern_idx < pattern_length:
    if pattern[pattern_idx] == arr[arr_idx]:
        leftmost[pattern_idx] = arr_idx
        pattern_idx += 1
        arr_idx += min_dist
    else:
        arr_idx += 1
    if arr_idx >= arr_length:
        break

rightmost = [INF for idx in range(pattern_length)]

pattern_idx, arr_idx = pattern_length-1, arr_length-1
while 0 <= pattern_idx:
    if pattern[pattern_idx] == arr[arr_idx]:
        rightmost[pattern_idx] = arr_idx
        pattern_idx -= 1
        arr_idx -= min_dist
    else:
        arr_idx -= 1
    if arr_idx < 0:
        break


# 3. TO SOLVE THE PROBLEM

safe_range = [[] for idx in range(type_cnt + 1)]
for idx in range(pattern_length):
    safe_range[pattern[idx]].append((leftmost[idx], rightmost[idx]))

valid = True
if INF in leftmost or INF in rightmost:
    valid = False

pointers = [0 for idx in range(type_cnt + 1)]
for idx in range(arr_length):
    num = arr[idx]
    while True:
        if len(safe_range[num]) <= pointers[num]:
            valid = False
            break
        else:
            left, right = safe_range[num][pointers[num]]
            if left <= idx <= right:
                break
            elif idx < left:
                valid = False
                break
            else:
                pointers[num] += 1

if valid:
    print("YES")
else:
    print("NO")