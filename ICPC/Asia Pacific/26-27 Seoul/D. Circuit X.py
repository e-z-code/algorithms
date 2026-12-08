import sys


# 2. SEGMENT TREE FUNCTIONS

def add(idx):

    now_node = idx + OFFSET
    while now_node > 0:
        seg_tree[now_node] += 1
        now_node >>= 1

def count(idx):

    result = 0

    left = OFFSET + idx
    right = node_cnt - 1
    while left <= right:
        if left % 2 == 1:
            result += seg_tree[left]
            left += 1
        if right % 2 == 0:
            result += seg_tree[right]
            right -= 1
        left >>= 1
        right >>= 1

    return result


# 1. TO GET THE INPUT

circuit_length, a, b = map(int, sys.stdin.readline().split())

circuitA = list(map(int, sys.stdin.readline().split()))
circuitB = list(map(int, sys.stdin.readline().split()))

num_to_idx = {}
for idx in range(circuit_length):
    num_to_idx[circuitA[idx]] = idx


# 3. TO COUNT INVERSION

OFFSET = 1 << 20
node_cnt = 1 << 21

seg_tree = [0 for node in range(node_cnt)]

inversion_cnt = 0
for idx in range(circuit_length):
    now_idx = num_to_idx[circuitB[idx]]
    inversion_cnt += count(now_idx)
    add(now_idx)


# 4. TO SOLVE THE PROBLEM

straight_cnt = circuit_length * (circuit_length - 1) // 2 - inversion_cnt

ans = 0
if a + b < 0:
    ans += (a + b) * straight_cnt
ans += min(a, b) * inversion_cnt

print(ans)