import numpy as np
import timeit


def sieve_numpy(N):
    if N < 2:
        return np.array([], dtype=int)
    is_prime = np.ones(N + 1, dtype=bool)
    is_prime[:2] = False
    p = 2
    while p * p <= N:
        if is_prime[p]:
            is_prime[p*p:N+1:p] = False
        p += 1
    return np.nonzero(is_prime)[0]


def primes_bruteforce(N):
    primes = []
    i = 2
    while i <= N:
        is_prime = True
        j = 2
        while j * j <= i:
            if i % j == 0:
                is_prime = False
                break
            j += 1
        if is_prime:
            primes.append(i)
        i += 1
    return primes


if __name__ == "__main__":
    N = 10**4



    #timeit
    reps = 10
    t_numpy = timeit.timeit(lambda: sieve_numpy(N), number=reps)
    t_brute = timeit.timeit(lambda: primes_bruteforce(N), number=reps)

    print(f"\nAverage runtime over {reps} runs:")
    print(f" NumPy sieve:   {t_numpy/reps:.6f} s")
    print(f" Bruteforce:    {t_brute/reps:.6f} s")

    print(sieve_numpy(N)) #bare sjekk 