# Test fixtures

`bbc_world.xml`, `hindu_international.xml` and `hindu_national.xml` are real feed
responses captured on 2026-11-10; `aljazeera_all.xml` is a real response captured
on 2026-11-26, and `eu_commission.xml` on 2026-12-11. They are frozen: tests assert exact counts derived from them, including

- items per feed: 33 (bbc_world), 60 (hindu_international), 60 (hindu_national),
  25 (aljazeera_all), 100 (eu_commission)
- NVIDIA keyword matches: 12 total (4 bbc_world, 8 hindu_international)
- the newest-item timestamps used by the ordering test
- the first Al Jazeera item's title, summary and link

**If you recapture these fixtures, update those counts in `tests/test_feeds.py`**
(search for `33`, `60`, `25`, `12`, `aljazeera`). The other files (`empty_valid_feed.xml`,
`encoding_override.xml`, `html_error_page.html`, `truncated_bbc.xml`) are
hand-made for specific failure cases.
