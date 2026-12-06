"""
COP 4045 - Homework 4, Problem 2: Functional Programming
Author: Ziya Batur Koroglu
"""

import functools
import itertools

# LCG constants (same as Problem 1)
M = 2 ** 32
A = 22695477
C = 1


def rnd_gen(x0, n):
    """Generator from Problem 1: yields n pseudo-random numbers (infinite if n < 0)."""
    x = x0
    count = 0
    while n < 0 or count < n:
        x = (A * x + C) % M
        count += 1
        yield x


# ---------------- Part a) ----------------
def gen_rndtup(m):
    """Infinite generator of tuples (a, b) with 0 <= a <= b < m.

    The numbers come from rnd_gen(1, -1), two at a time.
    """
    rnd = rnd_gen(1, -1)
    while True:
        a = next(rnd) % m
        b = next(rnd) % m
        # put the smaller number first so that a <= b
        if a > b:
            a, b = b, a
        yield (a, b)


def part_a():
    print("a) first 8 tuples from gen_rndtup(10):")
    print(list(itertools.islice(gen_rndtup(10), 8)))


# ---------------- Part b) ----------------
def part_b():
    print("b) first 8 tuples from gen_rndtup(10) with a + b >= 6:")
    # filterfalse drops the tuples where the lambda is True, i.e. a + b < 6
    big_tuples = itertools.filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10))
    print(list(itertools.islice(big_tuples, 8)))


# ---------------- Part c) ----------------
def part_c():
    print("c) first 8 tuples (a, b) with 0 <= a <= b <= 100:")
    # generator expressions: numbers between 0 and 100 from two different seeds
    gen_a = (x % 101 for x in rnd_gen(1, -1))
    gen_b = (x % 101 for x in rnd_gen(2, -1))
    # zip them together and keep only the tuples with a <= b
    tuples = ((a, b) for (a, b) in zip(gen_a, gen_b) if a <= b)

    count = 0
    for t in tuples:
        print(t, end=" ")
        count += 1
        if count == 8:
            break
    print()


# ---------------- Part d) ----------------
def part_d():
    print("d) first 10 random numbers between 0 and 100 divisible by 13:")
    numbers = map(lambda x: x % 101, rnd_gen(1, -1))          # numbers in 0..100
    div13 = filter(lambda x: x % 13 == 0, numbers)            # keep multiples of 13
    print(list(itertools.islice(div13, 10)))


# ---------------- Part e) ----------------
def part_e():
    print("e) sum of the first 10 tuples from gen_rndtup(10) with a + b >= 5:")
    good_tuples = filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10))
    first10 = list(itertools.islice(good_tuples, 10))
    print("   tuples:", first10)
    # add the tuples component-wise: map adds the matching elements of s and t
    total = functools.reduce(lambda s, t: tuple(map(lambda x, y: x + y, s, t)), first10)
    print("   sum:", total)


def main():
    part_a()
    part_b()
    part_c()
    part_d()
    part_e()


if __name__ == "__main__":
    main()
