# A finite-prime obstruction to equal density in A097324

**Chain.Ren · Independent research · [proof-v1.1.0](https://github.com/Asakitan/oeis-a097324/releases/tag/proof-v1.1.0) · 2026-11-27 (Australia/Sydney)**

OpenAI Codex contributed to the derivation, writing and verification.

In 2004 [Ralf Stephan](https://oeis.org/A097324) asked about the set $S$ of positive indices at which the reduced denominators of $2^n/n!$ and $[x^n]\exp(2x/(1-x))$ differ. In particular he conjectured that $S$ and its complement equipartition the positive integers.

**Theorem.** With density understood as natural asymptotic density,
$$\liminf_{X\to\infty}\frac{|S\cap[1,X]|}{X}\ \ge\
\frac{2428316865486934869955282391156191}{4831757965226067235548923351156191}>\frac12.$$
Thus the equipartition assertion is false, whether or not the density of $S$ exists. The infinitude assertion is true: every $n=11m+3$ with $m\ge1$ belongs to $S$. The largest gap between consecutive members is exactly seven.

## When an odd prime changes the denominator

Write $H_n=n![x^n]\exp(2x/(1-x))$. Expansion by powers of $x/(1-x)$ gives, for $n\ge1$,
$$H_n=\sum_{k=1}^n\binom{n-1}{k-1}\frac{n!}{k!}2^k.$$
In particular these are integers. All $2^k/k!$ have odd reduced denominator, since the exponent of 2 in $k!$ is $\sum_{j\ge1}\lfloor k/2^j\rfloor<k$. Both numbers in the question therefore have odd denominator. The denominator of $2^n/n!$ contains every odd prime power in $n!$ in full. The denominator of $H_n/n!$ differs precisely when an odd prime $p\le n$ divides $H_n$.

## Exact recurrence modulo a prime

The generating function $G=\exp(2x/(1-x))$ satisfies $(1-x)^2G'=2G$. Comparing coefficients yields $H_0=1,H_1=2$ and
$$H_{n+1}=2(n+1)H_n-n(n-1)H_{n-1}\quad(n\ge1).$$
For any odd prime $p$, $H_p\equiv 2^p\equiv2\bmod p$: all terms with $k<p$ in the sum contain $p$. At a multiple $mp$ the recurrence gives $H_{mp+1}\equiv2H_{mp}\pmod p$ (also true at zero). From there the coefficients repeat modulo $p$, so induction on $r$ gives $H_{mp+r}\equiv H_{mp}H_r$ for $0\le r\le p$, including the right endpoint. Induction on $m$ now gives $H_{mp+r}\equiv 2^mH_r\pmod p$.

Thus if $H_r\equiv0\pmod p$, every $n\ge p$ congruent to $r$ modulo $p$ belongs to $S$. In particular $H_3=44$ gives the claimed progression.

## The sharp gap bound

The same recurrence gives $H_7\equiv0\pmod{11}$ (also listed below). Thus the two progressions $11m+3,11m+7$ for $m\ge1$ both belong to $S$. Merged in increasing order they start at 14 and have gaps alternating between 4 and 7. Adding members only splits these gaps. Applying the finite factorial sum and the odd-prime criterion through 80 gives no member below 14 and yields 73 and 80 with no member strictly between them. Hence the upper bound seven is attained. The script checks these endpoint and exclusion facts by exact gcds.

## Counting a finite periodic subset

Take every odd prime $p\le157$ and form $R_p=\{0\le r<p:H_r\equiv0\bmod p\}$. The following rows list only nonempty sets, by applying the two-term recurrence above.

| $p$ | $R_p$ | $p$ | $R_p$ |
|---:|:---|---:|:---|
|11|3,7|89|72|
|19|4|97|77|
|23|12,17|101|62|
|29|12|103|47|
|37|16|107|85|
|43|10|127|23,74|
|47|6,16,41|131|89|
|53|35,46|137|128|
|59|12|139|54,113|
|67|22|151|35,61|
|71|36|157|5|

Beyond 157, the union of these residue classes is contained in $S$. By the Chinese remainder theorem the complement of this union occupies exactly $\prod_p(p-|R_p|)$ positions in a period of length $\prod_p p$. Its union therefore has density $1-\prod_p(1-|R_p|/p)$, the exact rational in the theorem. Lower density is monotone and deleting the finite initial segment does not change it. This proves the result. ∎

[Verification script](verify.py): computes the full table by modular recurrence, checks each residue against the independent factorial sum, and compares the CRT fraction using exact integers.
