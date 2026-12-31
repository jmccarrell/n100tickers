# Before 2003, Nasdaq's releases are the record of membership

Nasdaq's index data endpoint, the authority under [ADR 0004](0004-nasdaq-endpoint-is-the-membership-authority.md), starts on 2003-01-02.  Before that day, a membership change is recorded from a document that states the index change and its effective day: Nasdaq's release, or a full reprint of it; failing that, the SEC filing or release of a company involved.  A year's opening list is the next year's opening list with the year's changes undone, so the chain starts from the endpoint's list of 2003-01-02.

A year ships only when every change in it, renames included, has an exact effective day from a public source, and at least one public full member list dated within the year agrees with the replayed list on its date.  A list of company names is enough.

When sources disagree, Nasdaq's latest release wins, and a release's body outranks its title or an index page.  On the effective day, a release outranks Nasdaq's component page and any filing.  Every full list found within the year must agree with the replay; a difference is explained from a public source, or the year does not ship.

Narrower cases also count, first used for 1999:

- **Nasdaq states the day and the full lists show the companies.**  When Nasdaq's dated list of notices has a component change with no company named, and the full lists on either side of it leave exactly one pair that no document dates, that pair is recorded on that day and marked as inferred in the year file.  First used for VISX replacing Nordstrom, 1999-06-10.
- **Nasdaq states a rename's day.**  A Nasdaq notice about the index that gives the new ticker and its effective day dates a rename when the company's own filings give no day.

## Considered Options

- **A delisting or merger date stands in for a lost release.**  Rejected, as in [ADR 0002](0002-membership-dates-follow-nasdaq-index-effective-date.md): a security can stay in the index after it stops trading.  Such dates, and news reports, only point to where to look.
- **The replay alone is enough, with no full list from the year.**  Rejected: a missed change or rename could go unnoticed.

## Consequences

- Coverage stops at the first year that fails either test.
- A rename is dated from the company's own filing or release, or failing that from Nasdaq's notice.  Two full lists show only that it happened between them.
- A list of names catches a missed change but not every rename, so a year checked only against names is less certain about tickers.
- Each change in a year file names the document that states it, or is marked as inferred and names the documents it is inferred from, and the file's header names a full member list that agrees.
