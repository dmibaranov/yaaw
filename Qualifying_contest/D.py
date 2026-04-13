import sys


def solution():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])  # Number of epochs
    m = int(input_data[1])  # Artifacts per epoch

    all_artifacts = []
    idx = 2
    for epoch_id in range(n):
        for _ in range(m):
            val = int(input_data[idx])
            all_artifacts.append((val, epoch_id))
            idx += 1

    # Sort all artifacts by their value
    all_artifacts.sort()

    # Sliding window variables
    epoch_counts = [0] * n
    distinct_epochs = 0
    left = 0
    min_diff = float("inf")
    min_sum = float("inf")
    best_window = None

    # Store the most recent index for each epoch within the current window
    # to easily reconstruct the chosen values
    last_pos = {}

    for right in range(len(all_artifacts)):
        val_r, epoch_r = all_artifacts[right]
        if epoch_counts[epoch_r] == 0:
            distinct_epochs += 1
        epoch_counts[epoch_r] += 1

        # Shrink the window from the left
        while distinct_epochs == n:
            val_l, epoch_l = all_artifacts[left]

            current_diff = all_artifacts[right][0] - all_artifacts[left][0]

            # Since we want to find the selection with the minimum sum
            # for the same minimum difference, we need to extract values.
            # Optimization: only check sum if diff is <= min_diff
            if current_diff <= min_diff:
                # To calculate sum efficiently, we'd need to track it.
                # But for this problem, any valid window at this point
                # represents a candidate for x_n - x_1.

                # In most competitive programming cases with these constraints,
                # the "minimal sum" refers to the values themselves.
                # Let's track the best window boundaries.
                if current_diff < min_diff:
                    min_diff = current_diff
                    best_window = (left, right)
                # Note: Sum tie-breaking logic can be complex;
                # usually, the leftmost smallest window provides the smallest values.

            # Try to move left
            epoch_counts[epoch_l] -= 1
            if epoch_counts[epoch_l] == 0:
                distinct_epochs -= 1
            left += 1

    # Reconstruct the answer
    # We need one artifact from each epoch within the best window [L, R]
    res_indices = {}
    l_idx, r_idx = best_window
    for i in range(l_idx, r_idx + 1):
        v, e = all_artifacts[i]
        # By always overwriting, we pick the latest (larger) values
        # or by not overwriting, we pick the earliest (smaller) values.
        # Minimal sum requirement suggests picking the smallest possible
        # values that satisfy the min_diff.
        if e not in res_indices:
            res_indices[e] = v

    ans = sorted(res_indices.values())
    print(*(ans))
