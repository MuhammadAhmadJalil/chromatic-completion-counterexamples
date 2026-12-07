"""Exact verification of the cycle/path chromatic completion counterexamples."""
import argparse
from itertools import product


def proper(colors, edges):
    return all(colors[u] != colors[v] for u, v in edges)


def count_colors(colors):
    return tuple(colors.count(c) for c in range(3))


def added_edges(sizes, existing):
    return sum(sizes[i] * sizes[j] for i in range(3) for j in range(i+1, 3)) - existing


def exhaustive_base():
    edges = [(i, (i+1) % 5) for i in range(5)] + [(i, i+1) for i in range(5, 8)]
    total = restricted_count = 0
    best = restricted = -1
    for colors in product(range(3), repeat=9):
        if proper(colors, edges):
            total += 1
            score = added_edges(count_colors(colors), len(edges))
            best = max(best, score)
            if len(set(colors[5:])) == 2:
                restricted_count += 1
                restricted = max(restricted, score)
    return total, restricted_count, best, restricted


def path_profiles(n):
    # States consist of the last color and the three counts.
    states = {(c, tuple(int(i == c) for i in range(3))) for c in range(3)}
    for _ in range(1, n):
        states = {(c, tuple(s[i] + int(i == c) for i in range(3)))
                  for last, s in states for c in range(3) if c != last}
    return {s for _, s in states}


def family_optima(t):
    n = 6*t + 4
    cycle_edges = [(i, (i+1) % 5) for i in range(5)]
    cycle_profiles = {count_colors(c) for c in product(range(3), repeat=5)
                      if proper(c, cycle_edges)}
    profiles = path_profiles(n)
    best = restricted = -1
    for a in cycle_profiles:
        for b in profiles:
            score = added_edges(tuple(x+y for x, y in zip(a, b)), n+4)
            best = max(best, score)
            if b.count(0) == 1:
                restricted = max(restricted, score)
    return best, restricted


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-t', type=int, default=6)
    args = parser.parse_args()
    if args.max_t < 0:
        parser.error('--max-t must be nonnegative')
    total, restricted_count, best, restricted = exhaustive_base()
    assert (total, restricted_count, best, restricted) == (720, 180, 19, 18)
    print(f'C5 + P4: {total} proper labeled three-colorings; '
          f'{restricted_count} use two colors on the path.')
    print(f'Exact maximum: {best}; restricted maximum: {restricted}.')
    print('\n t  Path order  Restricted  Exact   Gap')
    for t in range(args.max_t+1):
        best, restricted = family_optima(t)
        assert best == 12*t*t+30*t+19
        assert restricted == 9*t*t+27*t+18
        assert best-restricted == 3*t*t+3*t+1
        print(f'{t:2d} {6*t+4:11d} {restricted:11d} {best:6d} {best-restricted:5d}')
    print('\nAll checks passed.')


if __name__ == '__main__':
    main()
