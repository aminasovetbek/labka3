nums = list(map(int, input().split()))

primes = list(filter(
    lambda n: n > 1 and all(n % i != 0 for i in range(2, n)),
    nums
))

if primes:
    print(*primes)
else:
    print("No primes")




