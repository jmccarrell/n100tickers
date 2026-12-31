import datetime

from nasdaq_100_ticker_history import tickers_as_of

from .helpers import _test_at_year_boundary, _test_one_swap

num_tickers_1999 = 100


def test_year_boundary_1999_2000() -> None:
    _test_at_year_boundary(2000)


def test_tickers_1999() -> None:
    assert len(tickers_as_of(1999, 1, 1)) == num_tickers_1999

    _test_one_swap(datetime.date.fromisoformat("1999-01-13"), "HBOC", "CMVT", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-03-10"), "TCOMA", "ATHM", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-03-18"), "NSCP", "CMGI", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-05-05"), "JCOR", "UNPH", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-05-25"), "MCCRK", "CNET", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-05-28"), "FORE", "LCOS", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-06-10"), "NOBE", "VISX", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-06-25"), "ASND", "SEBL", num_tickers_1999)
    # The same day, PacifiCare's two share classes became one.
    _test_one_swap(datetime.date.fromisoformat("1999-06-25"), "PHSYB", "PHSY", num_tickers_1999)
    # A rename: Uniphase became JDS Uniphase.
    _test_one_swap(datetime.date.fromisoformat("1999-07-06"), "UNPH", "JDSU", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-07-14"), "AMFM", "CNXT", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-08-04"), "QNTM", "CIEN", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-09-09"), "FDLNB", "GBLX", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-10-06"), "CNTO", "EBAY", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-10-27"), "CEXP", "VSTR", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-11-22"), "COMR", "RNWK", num_tickers_1999)
    _test_one_swap(datetime.date.fromisoformat("1999-12-30"), "QWST", "GMST", num_tickers_1999)


def test_annual_change_1999() -> None:
    before = tickers_as_of(1999, 12, 19)
    on = tickers_as_of(1999, 12, 20)
    assert len(before) == len(on) == num_tickers_1999
    assert before - on == set(
        "ADSK ANDW CATP CBRL EFII FAST FHCC LNCR MUEI ROST RTRSY RXSD STEI TECD WTHG".split()
    )
    assert on - before == set(
        "ADLAC AMCC BVSN DISH ITWO LGTO MEDI MFNX NSOL NTAP NXLK PMCS QLGC RFMD SDLI".split()
    )
