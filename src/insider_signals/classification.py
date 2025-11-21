# src/insider_signals/classification.py
from __future__ import annotations

from typing import List, Dict, Any, Tuple

import pandas as pd

from .config import ROLLER_INTRESSANTA, MIN_BELOPP_SIGNAL


def classify_by_company(
    agg: pd.DataFrame,
) -> tuple[
    List[tuple[str, List[Dict[str, Any]]]],
    List[tuple[str, List[Dict[str, Any]]]],
    List[tuple[str, str, str, float, float, str]],
]:
    """Klassificera bolag enligt dina tre kategorier."""
    bolagsgrupp = agg.groupby("Emittent")

    alla_tre: List[Tuple[str, List[Dict[str, Any]]]] = []
    tva_av_tre: List[Tuple[str, List[Dict[str, Any]]]] = []
    over_2m: List[Tuple[str, str, str, float, float, str]] = []

    for emittent, grp in bolagsgrupp:
        roller_i_bolag = set(grp["Befattning"])
        personer = grp[
            ["Person", "Befattning", "TotalBelopp", "Genomsnittspris", "Datum"]
        ].to_dict(orient="records")

        # Alla tre
        if (
            {"Styrelseordförande", "Verkställande direktör (VD)", "Ekonomichef"}.issubset(roller_i_bolag)
            or {"Styrelseordförande", "Verkställande direktör (VD)", "Finanschef"}.issubset(roller_i_bolag)
            or {"Styrelseordförande", "Verkställande direktör (VD)", "Finansdirektör"}.issubset(roller_i_bolag)
        ):
            alla_tre.append((emittent, personer))

        # Två av tre
        if len(roller_i_bolag & ROLLER_INTRESSANTA) == 2:
            tva_av_tre.append((emittent, personer))

        # Över beloppsgräns
        for rec in personer:
            if rec["TotalBelopp"] > MIN_BELOPP_SIGNAL:
                over_2m.append(
                    (
                        emittent,
                        rec["Person"],
                        rec["Befattning"],
                        rec["TotalBelopp"],
                        rec["Genomsnittspris"],
                        rec["Datum"],
                    )
                )

    return alla_tre, tva_av_tre, over_2m
