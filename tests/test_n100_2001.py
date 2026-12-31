import datetime

from nasdaq_100_ticker_history import tickers_as_of

from .helpers import _test_at_year_boundary, _test_one_swap

num_tickers_2001 = 100


def test_year_boundary_2001_2002() -> None:
    _test_at_year_boundary(2002)


def test_tickers_2001() -> None:
    assert len(tickers_as_of(2001, 1, 1)) == num_tickers_2001

    _test_one_swap(datetime.date.fromisoformat("2001-02-13"), "SDLI", "BRCD", num_tickers_2001)
    _test_one_swap(datetime.date.fromisoformat("2001-03-13"), "BMCS", "NVLS", num_tickers_2001)
    _test_one_swap(datetime.date.fromisoformat("2001-05-31"), "VSTR", "NVDA", num_tickers_2001)
    # The release prints At Home as ATHMQ; its ordinary symbol is recorded.
    _test_one_swap(datetime.date.fromisoformat("2001-10-04"), "ATHM", "ADRX", num_tickers_2001)
    # Nasdaq moved this one to October 4, then back.
    _test_one_swap(datetime.date.fromisoformat("2001-10-05"), "EXDS", "GILD", num_tickers_2001)
    _test_one_swap(datetime.date.fromisoformat("2001-12-17"), "XOXO", "APOL", num_tickers_2001)


def test_annual_change_2001() -> None:
    before = tickers_as_of(2001, 12, 23)
    on = tickers_as_of(2001, 12, 24)
    assert len(before) == len(on) == num_tickers_2001
    assert before - on == set("ARBA BVSN CMGI CNET COMS INKT LVLT MCLD MFNX NOVL PALM PMTC RNWK".split())
    assert on - before == set("CDWC CEPH CHTR CYTC ESRX ICOS IDTI IMCL IVGN PDLI SEPR SNPS SYMC".split())
