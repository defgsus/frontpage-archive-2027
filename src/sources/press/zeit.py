from ...scraper import Scraper


class Zeit(Scraper):

    # they are completely hidden behind javascript
    DO_SCRAPE = False

    ID = "zeit.de"
    URL = "https://www.zeit.de/"
    USE_SESSION = False
    SUB_URLS = [
        ("index", URL + "index"),

        ("politik", URL + "politik/index"),
        ("gesellschaft", URL + "gesellschaft/index"),
        ("wirtschaft", URL + "wirtschaft/index"),
        ("kultur", URL + "kultur/index"),
        ("wissen", URL + "wissen/index"),
        ("gesundheit", URL + "gesundheit/index"),
        ("digital", URL + "digital/index"),
        ("campus", URL + "campus/index"),
        ("sinn", URL + "sinn/index"),
        ("arbeit", URL + "arbeit/index"),
        ("sport", URL + "sport/index"),
        ("zeit-magazin", URL + "zeit-magazin/index"),
        ("news", URL + "news/index"),
        ("christ-und-welt", URL + "christ-und-welt"),
    ]


class ZeitSchule(Scraper):
    # They do provide content but i am too lazy right now to fix the scraper
    # The SUB_URLS (and the whole page) have changed a lot
    DO_SCRAPE = False

    ID = "zeitfuerdieschule.de"
    URL = "https://www.zeitfuerdieschule.de"
    SUB_URLS = [
        ("index", URL),
        ("werte", URL + "/themen/werte/"),
        ("demokratie", URL + "/themen/demokratie/"),
        ("deutschland", URL + "/themen/deutschland/"),
    ]
