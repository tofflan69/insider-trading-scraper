# src/insider_signals/scraper.py
from __future__ import annotations

import time
import logging
from typing import Dict, List, Any

import requests
from bs4 import BeautifulSoup

from .config import BASE_URL, DEFAULT_PARAMS, HEADERS

logger = logging.getLogger(__name__)


def fetch_page(page: int, timeout: int = 20, retries: int = 3) -> str | None:
    params = DEFAULT_PARAMS.copy()
    params["page"] = page

    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(BASE_URL, params=params, headers=HEADERS, timeout=timeout)
            if resp.status_code == 200:
                resp.encoding = "utf-8"
                return resp.text
            else:
                logger.warning("Sida %s gav status %s (försök %s/%s)",
                               page, resp.status_code, attempt, retries)
        except Exception as e:
            logger.warning("Misslyckades att hämta sida %s (försök %s/%s): %s",
                           page, attempt, retries, e)

        time.sleep(2 * attempt)  # enkel backoff

    return None



def parse_table(html: str) -> List[Dict[str, Any]]:
    """Parsa tabellen på sidan och returnera råa transaktioner som list[dict]."""
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table", {"class": "table"})

    if not table or not table.tbody:
        logger.warning("Ingen tabell hittades i HTML:en.")
        return []

    rows_data: List[Dict[str, Any]] = []

    for r in table.tbody.find_all("tr"):
        cols = [c.get_text(strip=True).replace("\xa0", " ") for c in r.find_all("td")]
        if len(cols) < 14:
            continue

        publiceringsdatum = cols[0]
        emittent = cols[1]
        person = cols[2]
        befattning = cols[3]
        narstaende = cols[4]
        karaktar = cols[5]
        transaktionsdatum = cols[9]
        volym = cols[10].replace(" ", "").replace(",", ".")
        pris = cols[12].replace(",", ".")
        valuta = cols[13]

        rows_data.append(
            {
                "Publiceringsdatum": publiceringsdatum,
                "Emittent": emittent,
                "Person": person,
                "Befattning": befattning,
                "Närstående": narstaende,
                "Karaktär": karaktar,
                "Transaktionsdatum": transaktionsdatum,
                "Volym_raw": volym,
                "Pris_raw": pris,
                "Valuta": valuta,
            }
        )

    return rows_data


def scrape_pages(num_pages: int = 100, delay: float = 1.0) -> List[Dict[str, Any]]:
    """Scrapa flera sidor och returnera lista med alla rader."""
    all_rows: List[Dict[str, Any]] = []
    logger.info("Börjar hämta data (%s sidor)...", num_pages)

    for page in range(1, num_pages + 1):
        logger.info("Hämtar sida %s…", page)
        html = fetch_page(page)
        if not html:
            time.sleep(delay)
            continue
        rows = parse_table(html)
        all_rows.extend(rows)
        time.sleep(delay)

    logger.info("Klar med scraping. Totalt %s rader.", len(all_rows))
    return all_rows
