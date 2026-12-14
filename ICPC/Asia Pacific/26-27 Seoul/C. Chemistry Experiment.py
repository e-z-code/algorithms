import sys


# 2. FAST MULTIPLICATION FUNCTION
# Square of matrix [[1, 1], [j, 1]] always has the form of [[a, b], [b * j, a]].

def fast_exp(j, exp):

    if exp == 0:
        return 1, 0
    elif exp == 1:
        return 1, 1
    else:
        a, b = fast_exp(j, exp // 2)
        if exp % 2 == 0:
            return (a * a + b * b * j) % MOD, (2 * a * b) % MOD
        else:
            return (a * a + b * b * j + 2 * a * b * j) % MOD, (a * a + b * b * j + 2 * a * b) % MOD


# 1. TO GET THE INPUT AND PRE-CALCULATE COMBINATIONS

room_cnt, chemical_cnt, MOD = map(int, sys.stdin.readline().split())

factorial = [1 for j in range(chemical_cnt + 1)]
for j in range(1, chemical_cnt + 1):
    factorial[j] = factorial[j-1] * j % MOD

inv_factorial = [1 for j in range(chemical_cnt + 1)]
inv_factorial[chemical_cnt] = pow(factorial[chemical_cnt], MOD-2, MOD)
for j in range(chemical_cnt, 0, -1):
    inv_factorial[j-1] = inv_factorial[j] * j % MOD

combination = [factorial[chemical_cnt] * inv_factorial[chemical_cnt-j] * inv_factorial[j] % MOD for j in range(chemical_cnt + 1)]


# 3. TO SOLVE THE PROBLEM

# Let H(j) be the number of valid sequences using (at most) j chemicals.
# Then, answer equals to the sum(pow(-1, k-j) * C(k, j) * H(j)).

# Let Z(j) be the number of valid sequences end with zero, and X(j) with non-zero.
# Then, H(j) = Z(j) + X(j).
# Z(j+1) = Z(j) + X(j) and X(j+1) = j * Z(j) + X(j).

ans = 0
for j in range(chemical_cnt + 1):
    a, b = fast_exp(j, room_cnt)
    val = (a + b * j) % MOD
    if (chemical_cnt - j) % 2 == 0:
        ans += combination[j] * val
    else:
        ans -= combination[j] * val
    ans %= MOD
print(ans)