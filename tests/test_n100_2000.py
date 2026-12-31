import datetime

from nasdaq_100_ticker_history import tickers_as_of

from .helpers import _test_at_year_boundary, _test_one_swap

num_tickers_2000 = 100


def test_year_boundary_2000_2001() -> None:
    _test_at_year_boundary(2001)


def test_tickers_2000() -> None:
    assert len(tickers_as_of(2000, 1, 1)) == num_tickers_2000

    _test_one_swap(datetime.date.fromisoformat("2000-06-09"), "NSOL", "VRSN", num_tickers_2000)
    _test_one_swap(datetime.date.fromisoformat("2000-09-07"), "VISX", "JNPR", num_tickers_2000)
    # A rename: NEXTLINK became XO Communications.
    _test_one_swap(datetime.date.fromisoformat("2000-09-26"), "NXLK", "XOXO", num_tickers_2000)
    _test_one_swap(datetime.date.fromisoformat("2000-10-27"), "NTLI", "ARBA", num_tickers_2000)
    _test_one_swap(datetime.date.fromisoformat("2000-10-30"), "LCOS", "BRCM", num_tickers_2000)
    _test_one_swap(datetime.date.fromisoformat("2000-11-06"), "GBLX", "PALM", num_tickers_2000)


def test_annual_change_2000() -> None:
    before = tickers_as_of(2000, 12, 17)
    on = tickers_as_of(2000, 12, 18)
    assert len(before) == len(on) == num_tickers_2000
    assert before - on == set("ADPT APCC APOL DLTR LGTO MLHR NETA NWAC PHSY QTRN SIAL SNPS".split())
    assert on - before == set("ABGX BEAS CHKP EXDS FLEX HGSI IDPH INKT MERQ MLNM RATL TMPW".split())
