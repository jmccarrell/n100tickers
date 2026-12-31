import datetime

from .helpers import _test_at_year_boundary, _test_one_swap

num_tickers_2002 = 100


def test_year_boundary_2002_2003() -> None:
    _test_at_year_boundary(2003)


def test_tickers_2002() -> None:
    # The release prints Adelphia as ADLAE; its ordinary symbol is recorded.
    _test_one_swap(datetime.date.fromisoformat("2002-06-03"), "ADLAC", "DLTR", num_tickers_2002)
    # Nasdaq's index of releases gives the wrong day for this one.
    _test_one_swap(datetime.date.fromisoformat("2002-11-07"), "CEFT", "TEVA", num_tickers_2002)
