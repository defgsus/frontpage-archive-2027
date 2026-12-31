# Archive of news front pages

[![Scraper](https://github.com/defgsus/frontpage-archive-2027/actions/workflows/scraper.yml/badge.svg)](https://github.com/defgsus/frontpage-archive-2027/actions/workflows/scraper.yml)

Collects article headlines and stores them in [json files](docs/snapshots).

There is a pretty old article about the data on my pretty old blog: [defgsus.github.io/blog/2022/04/02/frontpage-archive.html](https://defgsus.github.io/blog/2022/04/02/frontpage-archive.html)

## Scraped sites:

| id                                                          | since      | pages | url                              |
|:------------------------------------------------------------|:-----------|------:|:---------------------------------|
| [bild.de](docs/snapshots/bild.de)                           | 2022-01-28 |    26 | https://www.bild.de              |
| [compact-online.de](docs/snapshots/compact-online.de)       | 2022-01-29 |     5 | https://www.compact-online.de/   |
| [faz.net](docs/snapshots/faz.net)                           | 2022-01-29 |    14 | https://www.faz.net/             |
| [fr.de](docs/snapshots/fr.de)                               | 2022-01-28 |     8 | https://www.fr.de/               |
| [gmx.net](docs/snapshots/gmx.net)                           | 2022-01-29 |     7 | https://www.gmx.net/             |
| [heise.de](docs/snapshots/heise.de)                         | 2022-01-28 |    12 | https://www.heise.de/            |
| [spiegel.de](docs/snapshots/spiegel.de)                     | 2022-01-28 |    21 | https://www.spiegel.de/          |
| [sueddeutsche.de](docs/snapshots/sueddeutsche.de)           | 2022-01-29 |     7 | https://www.sueddeutsche.de/     |
| [t-online.de](docs/snapshots/t-online.de)&nbsp;ϕ            | 2027-01-01 |     8 | https://www.t-online.de/         |
| [volksstimme.de](docs/snapshots/volksstimme.de)             | 2022-01-29 |     8 | https://www.volksstimme.de/      |
| [web.de](docs/snapshots/web.de)&nbsp;ϕ                      | 2027-01-01 |    11 | https://web.de                   |
| [welt.de](docs/snapshots/welt.de)                           | 2022-01-29 |    16 | https://www.welt.de              |
| [zeit.de](docs/snapshots/zeit.de)&nbsp;🫥                   | 2022-01-29 |    16 | https://www.zeit.de/             |
| [zeitfuerdieschule.de](docs/snapshots/zeitfuerdieschule.de) | 2022-01-29 |     5 | https://www.zeitfuerdieschule.de |

- ϕ: The scraper code for t-online.de and web.de was there since 2022 but for some reason the import statements were commented out and i realized only 5 years later :(
- 🫥: zeit.de has been heavily javascript protected in Sep. 2026. A plain GET request just returns 403. I actually marvel that the other sites still deliver their html without hassle. 

Script tags are also collected, so we can trace back the use of trackers and such.

Full htmls of the individual pages are archived once per month in [frontpage-archive](https://github.com/defgsus/frontpage-archive). Although i have not touched it in years.

This repo collects article titles, urls, teaser texts, author names, image urls and image texts. I'm in the habit of creating one repo every year, which each is about 1 gig in size:

- https://github.com/defgsus/frontpage-archive-2 (from 2022)
- https://github.com/defgsus/frontpage-archive-2023
- https://github.com/defgsus/frontpage-archive-2024
- https://github.com/defgsus/frontpage-archive-2025
- https://github.com/defgsus/frontpage-archive-2026
- https://github.com/defgsus/frontpage-archive-2027 (this one)

However, i'm not so much in the habit of checking often, if the scrapers still work. Whenever i do check, something is broken. Fortunately, most pages switch to using `<article>` tags and do it more or less the same. The [src/scraper.py](src/scraper.py) base class handles them quite well so fixing a particular scraper, in most cases, just means to delete the custom `iter_articles` method in the derived class. All individual scrapers are located in [src/sources](src/sources). I'd be very happy about contributions or fixes by like-minded people :-)

Here is a plot of the number of unique articles per month and publisher:

![plot of articles per month and publisher from 2022 to 2025](docs/num-unique-articles-graph.png)

The sueddeutsche and faz scrapers were broken for quite some time. And something magical seemed
to have happened at welt.de in the beginning of 2023. They either increased their
workload 5 times, put more AI slop on their page or somehow changed something in the html.
My scraper scripts were not changed in that year. The dents at the end of 2026 are either zeit.de going anti-scraping or some changes of publishers which are now fixed in this repo. 

All in all it's about 4.18 million article headlines right now (December 2026)

## Accessing the data

Check out [examples/](examples/) folder. 

Each commit overwrites the snapshot data so you need to go through the commits for historic data. [examples/count_all.py](examples/count_all.py) goes through all commits of all frontpage-archive repos and counts the number of new unique articles per day and outlet. It's pretty self-explanatory and uses [src/giterator](src/giterator) for convenient access to committed files. 

Create a virtual env, run `pip install -r requirements.txt` and then `python examples/count_all.py` to generate a json file with the counts.

However, it needs *some* patience as iterating through each repo takes a couple of minutes.

There is some overlap around the end/beginning of the years. I usually start the new year's repo at the end of the year and switch off the old one at the beginning of the next year. To be very precise, discard the commits for one repo whos timestamp is not in that year.

One more thing about counting articles: It *might* be okay to differentiate the articles by their urls but i would not bet on it. Headlines might change and urls usually contain part of the headline. To be scientific you'd likely need to extract the IDs of each publishers urls and thoroughly verify by hand.  


### TODO

Yeah, well... Every year i see this list and think to myself i should have started scraping them since the beginning. And then i redact.. 

- https://www.n-tv.de/
- https://www.handelsblatt.com/
- https://www.taz.de/
- https://www.wa.de/
- https://www.rnd.de/
- https://www.nzz.ch/
- https://www.bazonline.ch/
- https://www.focus.de/
- https://www.tagesschau.de/
- https://www.golem.de/
- https://www.kicker.de/
- https://www.achgut.com/
- https://www.stern.de/
