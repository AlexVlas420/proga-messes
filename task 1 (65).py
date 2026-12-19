import sys


def main() -> None:
    lines = sys.stdin.read().splitlines()
    if not lines:
        return

    first_nums = list(map(int, lines[0].split()))
    second_nums = list(map(int, lines[1].split()))

    first_set = set(first_nums)
    second_set = set(second_nums)

    intersection = sorted(first_set & second_set)

    print(" ".join(map(str, intersection)))


if __name__ == "__main__":
    main()
