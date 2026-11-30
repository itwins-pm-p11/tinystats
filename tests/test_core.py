import pytest
from tinystats import mean, median, variance, stdev


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5


def test_median_odd():
    assert median([3, 1, 2]) == 2


def test_median_even():
    assert median([4, 1, 3, 2]) == 2.5


def test_median_single():
    assert median([7]) == 7


def test_median_two():
    assert median([1, 4]) == 2.5


def test_variance():
    assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(4.571428571)


def test_stdev_population():
    assert stdev([2, 4, 4, 4, 5, 5, 7, 9], ddof=0) == pytest.approx(2.0)


def test_empty():
    with pytest.raises(ValueError):
        mean([])
