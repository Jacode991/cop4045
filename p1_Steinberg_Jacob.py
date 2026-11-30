# p1_Steinberg_Jacob.py
# Jacob Steinberg
# COP 4045 - Problem 1: Random Number Generator

from collections.abc import Iterator


M = 2 ** 32
A = 22695477
C = 1


class RndSeq:

    def __init__(self, x0: int, n: int) -> None:
        self._x = x0
        self._n = n
        self._count = 0

    def __iter__(self) -> 'RndSeq':
        return self

    def __next__(self) -> int:
        if self._n >= 0 and self._count >= self._n:
            raise StopIteration

        self._x = (A * self._x + C) % M
        self._count += 1
        return self._x


def rnd_gen(x0: int, n: int) -> Iterator[int]:
    x = x0
    count = 0

    while n < 0 or count < n:
        x = (A * x + C) % M
        count += 1
        yield x


def main() -> None:
    print('Part A - RndSeq (seed = 2):')
    print(list(RndSeq(2, 10)))
    print()
    print('Part B - rnd_gen (seed = 2):')
    print(list(rnd_gen(2, 10)))


if __name__ == '__main__':
    main()
