import sys


def solution():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    k = int(input_data[1])

    # Platforms are only at 0, n, and the given x_i coordinates
    # Using a boolean array for O(1) access since n <= 10^5
    is_platform = [False] * (n + 1)
    is_platform[0] = True
    is_platform[n] = True
    for i in range(k):
        is_platform[int(input_data[2 + i])] = True

    # dp[i] = min jumps to reach 'n' from point 'i'
    # Use float('inf') to represent unreachable states
    dp = [float("inf")] * (n + 1)
    dp[n] = 0

    # Fill DP table backwards
    for i in range(n - 1, -1, -1):
        if not is_platform[i]:
            continue

        res1 = dp[i + 1] if i + 1 <= n else float("inf")
        res2 = dp[i + 2] if i + 2 <= n else float("inf")

        best = min(res1, res2)
        if best != float("inf"):
            dp[i] = 1 + best

    # If start point 0 can't reach n
    if dp[0] == float("inf"):
        print("-1")
        return

    # Output minimum jumps
    print(int(dp[0]))

    # Reconstruct path lexicographically
    # We prefer jump '1' over jump '2'
    path = []
    curr = 0
    while curr < n:
        # Check if jumping 1 is valid and optimal
        if curr + 1 <= n and is_platform[curr + 1] and dp[curr + 1] == dp[curr] - 1:
            path.append("1")
            curr += 1
        else:
            # Otherwise, jumping 2 must be the optimal move
            path.append("2")
            curr += 2

    print("".join(path))


if __name__ == "__main__":
    solution()
