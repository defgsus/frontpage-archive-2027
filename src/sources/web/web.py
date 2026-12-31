from typing import Generator

from ...scraper import Scraper


class WebDE(Scraper):
    ID = "web.de"
    URL = "https://web.de"
    SUB_URLS = [
        ("gesundheit", URL + "/magazine/gesundheit/"),
        ("index", URL),
        ("kolumnen", URL + "/magazine/kolumnen/"),
        ("news", URL + "/magazine/news/"),
        ("panorama", URL + "/magazine/panorama/"),
        ("politik", URL + "/magazine/politik/"),
        ("ratgeber", URL + "/magazine/ratgeber/"),
        ("service", URL + "/magazine/services/"),
        ("sport", URL + "/magazine/sport/"),
        ("unterhaltung", URL + "/magazine/unterhaltung/"),
        ("wirtschaft", URL + "/magazine/wirtschaft/"),
        ("wissen", URL + "/magazine/wissen/"),
    ]

    def iter_articles(self, url: str, filename: str, content: str) -> Generator[dict, None, None]:
        if filename == "index":
            yield from super().iter_articles(url, filename, content)
            return

        soup = self.to_soup(content)
        for tag in soup.find_all("div", {"class": "teaser"}):

            headline = self.find_headline(tag)
            headline = self.strip(headline)
            if not headline:
                break

            article = self.create_article_dict(
                title=headline,
                url=tag.find("a").attrs["href"],
            )

            topic = tag.find("div", {"class": "kicker"})
            topic = self.strip(topic)
            if topic:
                if filename == "kolumnen":
                    article["author"] = topic
                else:
                    article["topic"] = topic

            image = tag.find("img")
            if image and image.get("src"):
                article["image_url"] = image["src"]
                article["image_title"] = self.strip(
                    image.get("alt") or image.get("title")
                )

            # author
            if div := tag.find("div", {"class": "teaser__meta"}):
                if span := div.find("span", {"class": "multiple"}):
                    author = self.strip(span)
                    if author:
                        if author.startswith("von "):
                            author = author[4:]
                        article["author"] = author

            yield article
