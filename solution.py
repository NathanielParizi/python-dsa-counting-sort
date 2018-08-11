def sort_values(values, budget=65536):
    """Count occurrences by integer offset, enforcing a bucket limit for sparse ranges."""
    if budget < 1:
        raise ValueError("invalid bucket limit")
    if not values:
        return
    low = min(values)
    width = max(values) - low + 1
    if width > budget:
        raise ValueError("range exceeds bucket limit")
    counts = [0] * width
    for item in values:
        counts[item - low] += 1
    index = 0
    for offset, count in enumerate(counts):
        for _ in range(count):
            values[index] = low + offset
            index += 1
