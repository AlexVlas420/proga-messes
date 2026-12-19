import sys
from collections import Counter


def main() -> None:
    text = sys.stdin.read()
    if not text:
        return

    words = text.split()
    if not words:
        return

    freq = Counter(words)
    max_freq = max(freq.values())
    candidates = [w for w, c in freq.items() if c == max_freq]
    answer = min(candidates)

    print(answer)


if __name__ == "__main__":
    main()
