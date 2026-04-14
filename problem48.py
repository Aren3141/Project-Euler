MOD = 10**10
total = 0

for x in range(1, 1001):
    total += pow(x, x, MOD)

print(total % MOD)