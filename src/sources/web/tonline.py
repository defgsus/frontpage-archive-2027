from ...scraper import Scraper


class TOnline(Scraper):
    ID = "t-online.de"
    URL = "https://www.t-online.de/"
    SUB_URLS = [
        ("index", URL),
        ("politik", URL + "nachrichten/"),
        ("panorama", URL + "nachrichten/panorama/"),
        ("sport", URL + "sport/"),
        ("unterhaltung", URL + "unterhaltung/"),
        ("finanzen", URL + "finanzen/"),
        ("ukraine", URL + "ukraine/"),
        ("gesundheit", URL + "gesundheit/"),
        ("leben", URL + "leben/"),
        ("spiele", URL + "spiele/"),
        ("klima", URL + "klima/"),
        ("mobilitaet", URL + "mobilitaet/"),
        ("digital", URL + "digital/"),
        ("heim-garten", URL + "heim-garten/"),
        ("wetter", URL + "wetter/"),
        ("kaufberatung", URL + "kaufberatung/"),
    ]
    SUB_LINK_NAMES = [
        "Coronavirus",
    ]