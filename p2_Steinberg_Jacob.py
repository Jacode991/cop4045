# p2_Steinberg_Jacob.py
# Jacob Steinberg
# COP 4045 - Homework 4 - Problem 2: Functional Programming


from collections.abc import Iterator
from functools import reduce
from itertools import filterfalse, islice

from p1_Steinberg_Jacob import rnd_gen


def gen_rndtup(m: int) -> Iterator[tuple[int, int]]:

    numbers = rnd_gen(1, -1)

    while True:
        a = next(numbers) % m
        b = next(numbers) % m
        yield (min(a, b), max(a, b))


def main() -> None:
    print('Part A -First 8 random tuples with m = 10:')
    print(list(islice(gen_rndtup(10), 8)))

    print('\nPart B - First 8 tuples with a + b >= 6:')
    pairs = filterfalse(lambda pair: sum(pair) < 6, gen_rndtup(10))
    print(list(islice(pairs, 8)))

    print('\nPart C - First 8 tuples with 0 <= a <= b <= 100:')
    first = (number % 101 for number in rnd_gen(1, -1))
    second = (number % 101 for number in rnd_gen(2, -1))
    ordered = ((a, b) for a, b in zip(first, second) if a <= b)
    for pair in islice(ordered, 8):
        print(pair, end=' ')
    print()

    print('\nPart D - First 10 numbers divisible by 13:')
    numbers = map(lambda number: number % 101, rnd_gen(1, -1))
    divisible = filter(lambda number: number % 13 == 0, numbers)
    print(list(islice(divisible, 10)))

    print('\nPart E - Component-wise sum of first 10 qualifying tuples:')
    scored = map(lambda pair: (pair, sum(pair)), gen_rndtup(m=10))
    qualifying = filter(lambda item: item[1] >= 5, scored)
    first_ten = islice(qualifying, 10)
    total = reduce(
        lambda acc, item: (acc[0] + item[0][0], acc[1] + item[0][1]),
        first_ten,
        (0, 0),
    )
    print(total)


if __name__ == '__main__':
    main()
  
