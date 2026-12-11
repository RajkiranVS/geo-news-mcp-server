'''
Write the invented feeds in tests/fixtures/. Run from the project root:

    python tests/make_fixtures.py

The headlines are made up and the links go to example.com, so the repo does not
republish anyone's news. What is copied from the real feeds is their format: CDATA,
escaping, tracking parameters, date styles and time zones.
'''
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

FIXTURES = Path(__file__).parent / "fixtures"
TOPICS = ["library", "chess club", "bakery", "footbridge", "museum", "tram line", "orchard", "lighthouse",
          "choir", "botanic garden", "ferry", "observatory"]
EVENTS = ["reopens after repairs", "marks its anniversary", "extends its opening hours", "welcomes new volunteers",
          "wins a design prize"]

Story = tuple[str, str]  # title, summary


def stories(count: int, special: dict[int, Story]) -> list[Story]:
    '''Invented stories; `special` replaces the ones that tests look for.'''
    plain = [(f"Sample {n}: {TOPICS[n % 12]} {EVENTS[n % 5]}", f"Invented summary {n} about a {TOPICS[n % 12]}.")
             for n in range(1, count + 1)]
    return [special.get(n, story) for n, story in enumerate(plain)]


def dates(newest: datetime, oldest: datetime, count: int) -> list[datetime]:
    '''Evenly spaced, newest first, hitting both ends exactly.'''
    step = (newest - oldest) / (count - 1)
    return [(newest - step * n).replace(microsecond=0) for n in range(count - 1)] + [oldest]


def rss_date(when: datetime, zone: str) -> str:
    return when.strftime("%a, %d %b %Y %H:%M:%S ") + zone


def bbc_style(encoding: str = "UTF-8") -> str:
    '''CDATA titles, GMT dates, "?at_medium=RSS&at_campaign=rss" on links.'''
    nvidia = {0: ("Sample: Nvidia sponsors a school robotics fair", "Pupils build small robots."),
              7: ("Sample: robotics fair returns", "NVIDIA lends equipment to the pupils."),
              12: ("Sample: café adds an nvidia-themed quiz night", "Teams answer ten questions."),
              20: ("Sample: museum shows old graphics cards", "One early Nvidia card is on display.")}
    when = dates(datetime(2026, 11, 10, 3, 58, 13), datetime(2026, 11, 8, 0, 48, 59), 33)
    items = "".join(f"""
        <item>
            <title><![CDATA[{title}]]></title>
            <description><![CDATA[{summary}]]></description>
            <link>https://example.com/world/{n}?at_medium=RSS&amp;at_campaign=rss</link>
            <guid isPermaLink="false">https://example.com/world/{n}#0</guid>
            <pubDate>{rss_date(date, "GMT")}</pubDate>
            <media:thumbnail width="240" height="134" url="https://example.com/world/{n}.jpg"/>
        </item>""" for n, ((title, summary), date) in enumerate(zip(stories(33, nvidia), when)))
    return (f'<?xml version="1.0" encoding="{encoding}"?><rss xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom" '
            'version="2.0" xmlns:media="http://search.yahoo.com/mrss/">\n    <channel>\n'
            "        <title><![CDATA[Invented world feed]]></title>\n"
            "        <description><![CDATA[Invented sample data for tests. Not real news.]]></description>\n"
            "        <link>https://example.com/world</link>\n        <generator>make_fixtures.py</generator>\n"
            f"        <language><![CDATA[en-gb]]></language>{items}\n    </channel>\n</rss>")


def hindu_style(section: str, newest: datetime, oldest: datetime, special: dict[int, Story]) -> str:
    '''One line, CDATA links and dates, +0530 times.'''
    items = "".join(
        f"<item><title><![CDATA[{title}]]></title><description><![CDATA[{summary}]]></description>"
        f"<link><![CDATA[https://example.com/{section}/article{n}.ece]]></link>"
        f'<guid isPermaLink="false">article-{section}-{n}</guid><category><![CDATA[Sample]]></category>'
        f'<pubDate><![CDATA[{rss_date(date, "+0530")}]]></pubDate></item>'
        for n, ((title, summary), date) in enumerate(zip(stories(60, special), dates(newest, oldest, 60))))
    return ('<?xml version="1.0" encoding="UTF-8"?><rss xmlns:atom="http://www.w3.org/2005/Atom" '
            'xmlns:media="http://search.yahoo.com/mrss/" version="2.0"><channel>'
            f"<title>Invented {section} feed</title><link>https://example.com/{section}/</link>"
            "<description><![CDATA[Invented sample data for tests. Not real news.]]></description>"
            f"<ttl>60</ttl><language>en-US</language>{items}</channel></rss>")


def aljazeera_style() -> str:
    '''No XML declaration, double-escaped apostrophes inside CDATA, "?traffic_source=rss" on links.'''
    special = {0: ("Sample town’s council approves a new footbridge",
                   "The council&#039;s vote ends the ferry&#039;s long run as the only crossing."),
               4: ("Sample: North Korea hosts a table tennis final", "Players arrive for the event."),
               9: ("Sample: Ukraine and Russian chess players share a prize", "The final ended in a draw."),
               15: ("Sample: Gaza library opens a reading room", "Readers can borrow two books.")}
    when = dates(datetime(2026, 11, 26, 5, 9, 55), datetime(2026, 11, 25, 20, 52, 32), 25)
    items = "".join(f"""
			<item>
				<link>https://example.com/all/{n}?traffic_source=rss</link>
				<title>{escape(title)}</title>
				<description><![CDATA[{summary}]]></description>
				<pubDate>{rss_date(date, "+0000")}</pubDate>
				<category>Sample</category>
			</item>""" for n, ((title, summary), date) in enumerate(zip(stories(25, special), when)))
    return ('<rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/">\n\t<channel>\n'
            "\t\t<title>Invented all-news feed &#8211; sample data</title>\n\t\t<link>https://example.com/all</link>\n"
            "\t\t<description>Invented sample data for tests. Not real news.</description>\n"
            f"\t\t<language>en</language>{items}\n\t</channel>\n</rss>\n")


def main() -> None:
    bbc = bbc_style()
    nvidia = {n: (f"Sample {n}: Nvidia opens a training room", "Invented summary.") if n % 2 else
              (f"Sample {n}: computer club meets", "Members try an NVIDIA demo.") for n in (3, 8, 14, 21, 27, 36, 44, 52)}
    nvidia[0] = ("Sample: newest international story", "It has the latest time once zones are compared.")
    files = {
        "bbc_world": bbc,
        "encoding_override": bbc_style("us-ascii"),  # wrong on purpose: the text has an é
        "truncated_bbc": bbc[:bbc.index("<media:thumbnail", bbc.index("/world/15#0")) + len("<media:")],
        "hindu_international": hindu_style("international", datetime(2026, 11, 10, 12, 36, 10),
                                           datetime(2026, 11, 8, 20, 0, 0), nvidia),
        "hindu_national": hindu_style("national", datetime(2026, 11, 10, 12, 20, 0),
                                      datetime(2026, 11, 9, 23, 47, 49), {}),
        "aljazeera_all": aljazeera_style(),
    }
    for name, text in files.items():
        (FIXTURES / f"{name}.xml").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
