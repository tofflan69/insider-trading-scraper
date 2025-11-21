# src/insider_signals/processing.py
from __future__ import annotations

from typing import List, Dict, Any

import pandas as pd

from .config import ROLLER_INTRESSANTA


def clean_and_filter(rows_data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Konvertera råa rader till DataFrame, typkonvertera och filtrera på intressanta roller."""
    df = pd.DataFrame(rows_data).copy()

    # Konvertera volym/pris till numeric
    df["Volym"] = pd.to_numeric(df["Volym_raw"], errors="coerce").fillna(0)
    df["Pris"] = pd.to_numeric(df["Pris_raw"], errors="coerce").fillna(0)
    df["Summa_SEK"] = df["Volym"] * df["Pris"]

    mask = (
        df["Befattning"].isin(ROLLER_INTRESSANTA)
        & (
            df["Närstående"].isna()
            | (df["Närstående"].str.lower().isin(["nej", ""]))
        )
        & (df["Karaktär"].str.lower() == "förvärv")
    )

    return df.loc[mask, ["Emittent", "Person", "Befattning", "Transaktionsdatum", "Volym", "Pris", "Summa_SEK"]]


def aggregate_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregera transaktioner per emittent, person, befattning."""
    agg = (
        df.groupby(["Emittent", "Person", "Befattning"])
        .agg(
            Volym=("Volym", "sum"),
            TotalBelopp=("Summa_SEK", "sum"),
            Datum=("Transaktionsdatum", lambda x: ", ".join(sorted(set(x)))),
        )
        .reset_index()
    )

    agg["Genomsnittspris"] = agg["TotalBelopp"] / agg["Volym"]
    return agg
