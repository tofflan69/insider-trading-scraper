# src/insider_signals/reporting.py
from __future__ import annotations

from typing import List, Dict, Any, Tuple
from pathlib import Path


def write_text_report(
    alla_tre: List[Tuple[str, List[Dict[str, Any]]]],
    tva_av_tre: List[Tuple[str, List[Dict[str, Any]]]],
    over_2m: List[Tuple[str, str, str, float, float, str]],
    filepath: str = "reports/resultat_insyn.txt",
) -> None:
    """Skriv resultat till en textfil."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)  # 👈 se till att reports/ finns

    with path.open("w", encoding="utf-8") as f:
        f.write(
            "=== Bolag där Styrelseordförande, VD och Ekonomichef/Finanschef/Finansdirektör har handlat ===\n\n"
        )
        for emittent, personer in alla_tre:
            f.write(f"Bolag: {emittent}\n")
            for p in personer:
                f.write(
                    f"  {p['Befattning']}: {p['Person']} — {p['TotalBelopp']:.0f} SEK "
                    f"till genomsnittspris {p['Genomsnittspris']:.2f} SEK (datum: {p['Datum']})\n"
                )
            f.write("\n")

        f.write("\n=== Bolag där två av dessa roller har handlat ===\n\n")
        for emittent, personer in tva_av_tre:
            f.write(f"Bolag: {emittent}\n")
            for p in personer:
                f.write(
                    f"  {p['Befattning']}: {p['Person']} — {p['TotalBelopp']:.0f} SEK "
                    f"till genomsnittspris {p['Genomsnittspris']:.2f} SEK (datum: {p['Datum']})\n"
                )
            f.write("\n")

        f.write(
            "\n=== Poster där någon av dessa roller har handlat för över 2 000 000 SEK ===\n\n"
        )
        for emittent, person, bef, total, pris, datum in over_2m:
            f.write(
                f"{emittent}: {person} ({bef}) — {total:.0f} SEK till genomsnittspris {pris:.2f} SEK (datum: {datum})\n"
            )
