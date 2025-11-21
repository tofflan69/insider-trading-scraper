# src/insider_signals/__main__.py
import logging

from .scraper import scrape_pages
from .processing import clean_and_filter, aggregate_transactions
from .classification import classify_by_company
from .reporting import write_text_report


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


def main(num_pages: int = 100) -> None:
    rows = scrape_pages(num_pages=num_pages)
    df_filtered = clean_and_filter(rows)
    agg = aggregate_transactions(df_filtered)
    alla_tre, tva_av_tre, over_2m = classify_by_company(agg)
    write_text_report(alla_tre, tva_av_tre, over_2m)


if __name__ == "__main__":
    main()
