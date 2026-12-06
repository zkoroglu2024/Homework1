"""
COP 4045 - Homework 4, Problem 1: Random Number Generator
Author: Ziya Batur Koroglu

Linear congruential generator (LCG):
    X(n+1) = (a * X(n) + c) mod m
with m = 2**32, a = 22695477, c = 1.
"""

# LCG constants
M = 2 ** 32
A = 22695477
C = 1


class RndSeq:
    """Iterator that generates n pseudo-random numbers starting from seed x0.

    If n < 0 the sequence is infinite.
    """

    def __init__(self, x0, n):
        """Store the seed and how many numbers we need to generate."""
        self.x = x0          # current value in the sequence
        self.n = n           # how many numbers to generate (n < 0 means infinite)
        self.count = 0       # how many numbers we already generated

    def __iter__(self):
        """An iterator returns itself."""
        return self

    def __next__(self):
        """Return the next pseudo-random number or raise StopIteration."""
        # stop when we already generated n numbers (only if n >= 0)
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration
        self.x = (A * self.x + C) % M
        self.count += 1
        return self.x


def rnd_gen(x0, n):
    """Generator that yields n pseudo-random numbers starting from seed x0.

    If n < 0 the generator yields an infinite sequence.
    """
    x = x0
    count = 0
    while n < 0 or count < n:
        x = (A * x + C) % M
        count += 1
        yield x


def main():
    """Demonstrate the RndSeq class and the rnd_gen generator with seed 2."""
    print("RndSeq(2, 10):")
    print([i for i in RndSeq(2, 10)])

    print("rnd_gen(2, 10):")
    print(list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()
