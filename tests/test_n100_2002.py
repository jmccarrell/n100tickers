import datetime

from nasdaq_100_ticker_history import tickers_as_of

from .helpers import _test_at_year_boundary, _test_one_swap

num_tickers_2002 = 100


def test_year_boundary_2002_2003() -> None:
    _test_at_year_boundary(2003)


def test_tickers_2002() -> None:
    assert len(tickers_as_of(2002, 1, 1)) == num_tickers_2002

    # The release prints Adelphia as ADLAE; its ordinary symbol is recorded.
    _test_one_swap(datetime.date.fromisoformat("2002-06-03"), "ADLAC", "DLTR", num_tickers_2002)
    _test_one_swap(datetime.date.fromisoformat("2002-07-16"), "IMNX", "SIAL", num_tickers_2002)
    _test_one_swap(datetime.date.fromisoformat("2002-07-24"), "WCOM", "LNCR", num_tickers_2002)
    # Nasdaq's index of releases gives the wrong day for this one.
    _test_one_swap(datetime.date.fromisoformat("2002-11-07"), "CEFT", "TEVA", num_tickers_2002)
    _test_one_swap(datetime.date.fromisoformat("2002-11-19"), "CMCSK", "CMCSA", num_tickers_2002)
    _test_one_swap(datetime.date.fromisoformat("2002-12-16"), "GMST", "PDCO", num_tickers_2002)


def test_annual_change_2002() -> None:
    before = tickers_as_of(2002, 12, 22)
    on = tickers_as_of(2002, 12, 23)
    assert len(before) == len(on) == num_tickers_2002
    assert before - on == set(
        "ABGX ADRX AMCC ATML CHTR CNXT CYTC IDTI IMCL ITWO PDLI PMCS RATL SEPR VTSS".split()
    )
    assert on - before == set(
        "APCC CHRW EXPD FAST FHCC GNTX HSIC LAMR PETM PIXR PTEN ROST RYAAY WFMI XRAY".split()
    )
