import sys


# 2. FUNCTIONS TO SOLVE THE PROBLEM

def ray_casting(point, polygon):

    x, y = point

    cross_cnt = 0
    for idx in range(segment_cnt):

        x1, y1 = polygon[idx-1]
        x2, y2 = polygon[idx]

        if min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2):
            if (y2 - y1) * (x - x1) == (x2 - x1) * (y - y1):
                return True

        if (y < y1) != (y < y2):
            left_term = (x - x1) * (y1 - y2)
            right_term = (y - y1) * (x1 - x2)
            if (y1 > y2 and left_term < right_term) or (y1 < y2 and left_term > right_term):
                cross_cnt += 1

    if cross_cnt % 2 == 1:
        return True
    else:
        return False

def get_dist_squared(p1, p2):

    x1, y1 = p1
    x2, y2 = p2

    return pow(x1 - x2, 2) + pow(y1 - y2, 2)

def get_inner_product(v1, v2):

    x1, y1 = v1
    x2, y2 = v2

    return x1 * x2 + y1 * y2

def get_outer_product(v1, v2):

    x1, y1 = v1
    x2, y2 = v2

    return x1 * y2 - x2 * y1


# 1. TO GET THE INPUT

segment_cnt, max_dist = map(int, sys.stdin.readline().split())

points = list(map(int, sys.stdin.readline().split()))
polygon = []
for idx in range(segment_cnt):
    polygon.append((points[2*idx], points[2*idx+1]))

drone_cnt = int(sys.stdin.readline())

drones = []
for drone in range(drone_cnt):
    x, y = map(int, sys.stdin.readline().split())
    drones.append((x, y))


# 3. TO SOLVE THE PROBLEM

done = [0 for idx in range(drone_cnt)]

inner_cnt = 0
for idx in range(drone_cnt):
    if ray_casting(drones[idx], polygon):
        inner_cnt += 1
        done[idx] = 1

boundary_cnt = 0
for idx in range(drone_cnt):
    if not done[idx]:

        in_boundary = False
        for point in polygon:
            if get_dist_squared(drones[idx], point) <= pow(max_dist, 2):
                in_boundary = True
                break

        for point_idx in range(segment_cnt):

            x, y = polygon[point_idx-1]
            x1, y1 = drones[idx]
            x2, y2 = polygon[point_idx]

            vectorA = (x1 - x, y1 - y)
            vectorB = (x2 - x, y2 - y)

            if 0 <= get_inner_product(vectorA, vectorB) <= get_inner_product(vectorB, vectorB):
                if pow(get_outer_product(vectorA, vectorB), 2) <= get_inner_product(vectorB, vectorB) * pow(max_dist, 2):
                    in_boundary = True
                    break

        if in_boundary:
            boundary_cnt += 1

print(inner_cnt, boundary_cnt, drone_cnt - inner_cnt - boundary_cnt)