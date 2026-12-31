import datetime

from .helpers import _test_at_year_boundary, _test_one_swap

num_tickers_2001 = 100


def test_year_boundary_2001_2002() -> None:
    _test_at_year_boundary(2002)


def test_tickers_2001() -> None:
    # The release prints At Home as ATHMQ; its ordinary symbol is recorded.
    _test_one_swap(datetime.date.fromisoformat("2001-10-04"), "ATHM", "ADRX", num_tickers_2001)
    # Nasdaq moved this one to October 4, then back.
    _test_one_swap(datetime.date.fromisoformat("2001-10-05"), "EXDS", "GILD", num_tickers_2001)
