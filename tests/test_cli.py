import pytest

from calc import main


@pytest.mark.parametrize(
    "argv, expected",
    [
        (["add", "2", "3"], "5"),
        (["subtract", "2", "5"], "-3"),
        (["multiply", "-2", "1.5"], "-3.0"),
        (["divide", "7", "2"], "3.5"),
        (["modulo", "7", "3"], "1"),
        (["add", "100000000000000000000", "1"], "100000000000000000001"),
    ],
)
def test_prints_result(
    argv: list[str], expected: str, capsys: pytest.CaptureFixture[str]
) -> None:
    main(argv)
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.parametrize(
    "argv, message",
    [
        (["divide", "1", "0"], "cannot divide by zero"),
        (["modulo", "1", "0"], "cannot divide by zero"),
        (["add", "two", "3"], "invalid"),
        (["power", "2", "3"], "invalid choice"),
        (["add", "2"], "required"),
    ],
)
def test_bad_input_exits_with_error(
    argv: list[str], message: str, capsys: pytest.CaptureFixture[str]
) -> None:
    with pytest.raises(SystemExit) as error:
        main(argv)
    assert error.value.code == 2
    assert message in capsys.readouterr().err
