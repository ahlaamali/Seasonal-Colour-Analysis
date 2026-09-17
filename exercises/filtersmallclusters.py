


def filter_small_clusters(pairs, threshold=5.0):
    total = sum(count for rgb, count in pairs)

    kept = []
    for rgb, count in pairs:
        percent = (count / total) * 100
        if percent >= threshold:
            kept.append((rgb, count))

    return kept