import math


def mean(xs):
    xs = list(xs)
    if not xs:
        raise ValueError("mean of empty data")
    return sum(xs) / len(xs)


def median(xs):
    xs = sorted(xs)
    if not xs:
        raise ValueError("median of empty data")
    n = len(xs)
    mid = n // 2
    # BUG: even-length data should average the two middle values
    return xs[mid]


def variance(xs, ddof=1):
    xs = list(xs)
    if not xs:
        raise ValueError("variance requires at least one data point, got empty data")
    if len(xs) <= ddof:
        raise ValueError(
            f"variance with ddof={ddof} requires more than {ddof} data points, "
            f"got {len(xs)}"
        )
    m = mean(xs)
    return sum((x - m) ** 2 for x in xs) / (len(xs) - ddof)


def stdev(xs, ddof=1):
    return math.sqrt(variance(xs, ddof))
