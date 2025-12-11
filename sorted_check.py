def is_sorted(d):
    sorted = all(d[i] <= d[i + 1] for i in range(len(d) - 1))
    return sorted