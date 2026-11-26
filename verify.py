from fractions import Fraction
from math import comb, factorial, isqrt

odd_primes = [p for p in range(3, 158, 2)
              if all(p % k for k in range(2, isqrt(p)+1))]
fac = [factorial(i) for i in range(158)]
H = [1] + [sum(comb(n-1, k-1)*(fac[n]//fac[k])*2**k
                for k in range(1, n+1)) for n in range(1, 158)]
miss = Fraction(1)
for p in odd_primes:
    block = [1, 2]
    for r in range(2, p):
        block.append((2*r*block[-1]-(r-1)*(r-2)*block[-2]) % p)
    assert block == [a % p for a in H[:p]]
    roots = [r for r, a in enumerate(block) if a == 0]
    if roots:
        print(p, roots)
    miss *= Fraction(p-len(roots), p)
lower = 1-miss
assert H[3] == 44 and lower == Fraction(2428316865486934869955282391156191,
                                        4831757965226067235548923351156191)
assert lower > Fraction(1, 2)
print("Certified lower density:", lower)
