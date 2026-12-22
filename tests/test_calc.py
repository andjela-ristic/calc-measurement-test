import pytest

from calc import add, divide, modulo, multiply, subtract


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 1, 2),
        (2, 3, 5),
        (0, 0, 0),
        (0, 7, 7),
        (7, 0, 7),
        (-1, -1, -2),
        (-2, -3, -5),
        (-2, 3, 1),
        (-5, 5, 0),
        (5, -8, -3),
        (9, -9, 0),
        (10**18, 10**18, 2 * 10**18),
        (10**20, 1, 10**20 + 1),
    ],
)
def test_add_integers(a: int, b: int, expected: int) -> None:
    assert add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1.5, 2.5, 4.0),
        (0.1, 0.2, 0.3),
        (-1.25, 0.25, -1.0),
        (2, 0.5, 2.5),
    ],
)
def test_add_floats_and_mixed(a: float, b: float, expected: float) -> None:
    assert add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a, b", [(1, 2), (7, 4), (-3, 9), (100, -42), (0.5, 4)])
def test_add_is_commutative(a: float, b: float) -> None:
    assert add(a, b) == add(b, a)


@pytest.mark.parametrize("a, b, c", [(1, 2, 3), (-4, 10, 7), (0, -1, 1)])
def test_add_is_associative(a: int, b: int, c: int) -> None:
    assert add(add(a, b), c) == add(a, add(b, c))


@pytest.mark.parametrize("x", [0, 1, -1, 42, 123, 2.5])
def test_zero_is_identity(x: float) -> None:
    assert add(x, 0) == x
    assert add(0, x) == x


@pytest.mark.parametrize(
    "a, b, expected",
    [(5, 3, 2), (3, 5, -2), (0, 4, -4), (-2, -3, 1), (7, 0, 7), (0.3, 0.1, 0.2)],
)
def test_subtract(a: float, b: float, expected: float) -> None:
    assert subtract(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [(2, 3, 6), (-2, 3, -6), (-2, -3, 6), (5, 0, 0), (7, 1, 7), (0.1, 3, 0.3)],
)
def test_multiply(a: float, b: float, expected: float) -> None:
    assert multiply(a, b) == pytest.approx(expected)


@pytest.mark.parametrize(
    "a, b, expected",
    [(6, 3, 2), (7, 2, 3.5), (-6, 3, -2), (0, 5, 0), (1, 3, 1 / 3)],
)
def test_divide(a: float, b: float, expected: float) -> None:
    assert divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [0, 1, -2.5])
def test_divide_by_zero_raises(a: float) -> None:
    with pytest.raises(ZeroDivisionError):
        divide(a, 0)


@pytest.mark.parametrize(
    "a, b, expected",
    [(7, 3, 1), (6, 3, 0), (0, 5, 0), (-7, 3, 2), (7, -3, -2), (5.5, 2, 1.5)],
)
def test_modulo(a: float, b: float, expected: float) -> None:
    assert modulo(a, b) == pytest.approx(expected)


def test_modulo_by_zero_raises() -> None:
    with pytest.raises(ZeroDivisionError):
        modulo(1, 0)
