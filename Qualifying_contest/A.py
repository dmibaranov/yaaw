import sys


def solution():
    data = sys.stdin.read().split()

    if not data:
        return

    n, q = int(data[0]), int(data[1])

    a = [int(x) for x in data[2 : 2 + n]]

    diff = [0] * (n + 2)

    ptr = 2 + n
    for _ in range(q):
        l = int(data[ptr])
        r = int(data[ptr + 1])
        diff[l] += 1
        diff[r + 1] -= 1
        ptr += 2

    frequencies = []
    current_freq = 0
    for i in range(1, n + 1):
        current_freq += diff[i]
        frequencies.append(current_freq)

    frequencies.sort(reverse=True)
    a.sort(reverse=True)

    ans = 0
    for f, v in zip(frequencies, a):
        if f == 0:
            break
        ans += f * v

    print(ans)


if __name__ == "__main__":
    solution()
