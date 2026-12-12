# Test fixtures

Every story in these files is **invented**, except in `eu_commission.xml`. They copy the
real feeds' formats (CDATA, escaping, date styles, tracking parameters), not their news.

`bbc_world.xml`, `hindu_international.xml`, `hindu_national.xml`, `aljazeera_all.xml`,
`encoding_override.xml` and `truncated_bbc.xml` are written by `tests/make_fixtures.py`.
Tests assert counts and dates set there: change both together.

`empty_valid_feed.xml`, `html_error_page.html` and `uk_gov_middle_east.xml` are hand-made;
the last copies GOV.UK's Atom format, where entries have `<updated>` but no `<published>`.

`eu_commission.xml` is a real response captured on 2026-12-11: © European Union,
reused under [CC BY 4.0](https://commission.europa.eu/legal-notice_en), unchanged.

Don't save real responses from other publishers here: this repo is public.
