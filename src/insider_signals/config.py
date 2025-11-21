# src/insider_signals/config.py
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Accept-Language": "sv-SE,sv;q=0.9,en-US;q=0.8,en;q=0.7",
    "Referer": "https://marknadssok.fi.se/Publiceringsklient/",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Connection": "keep-alive",
}

BASE_URL = "https://marknadssok.fi.se/Publiceringsklient/sv-SE/Search/Search/Insyn"

DEFAULT_PARAMS = {
    "button": "search",
    "SearchFunctionType": "Insyn",
    "language": "sv-se",
    "paging": "True",
    "page": 1,
}

ROLLER_INTRESSANTA = {
    "Styrelseordförande",
    "Verkställande direktör (VD)",
    "Ekonomichef",
    "Finanschef",
    "Finansdirektör",
}

MIN_BELOPP_SIGNAL = 2_000_000
