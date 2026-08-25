"""Reproducible processing for district-level Zensus 2022 indicators."""

from __future__ import annotations

from pathlib import Path
import sqlite3
import unicodedata

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
FIGURES_DIR = PROJECT_ROOT / "figures"
DEMOGRAPHY_FILE = RAW_DIR / "Regionaltabelle_Demografie.xlsx"
EMPLOYMENT_FILE = RAW_DIR / "Regionaltabelle_Bildung_Erwerbstaetigkeit.xlsx"
DISTRICT_LEVEL = "Stadtkreis/kreisfreie Stadt/Landkreis"
SUPPRESSION_SYMBOLS = {"/", ".", "-", "–", "…", ""}
FEDERAL_STATES = {
    "01": "Schleswig-Holstein", "02": "Hamburg", "03": "Lower Saxony", "04": "Bremen",
    "05": "North Rhine-Westphalia", "06": "Hesse", "07": "Rhineland-Palatinate",
    "08": "Baden-Württemberg", "09": "Bavaria", "10": "Saarland", "11": "Berlin",
    "12": "Brandenburg", "13": "Mecklenburg-Western Pomerania", "14": "Saxony",
    "15": "Saxony-Anhalt", "16": "Thuringia",
}


def standardize_name(value: str) -> str:
    """Create a conservative English snake_case label."""
    value = unicodedata.normalize("NFKD", str(value)).encode("ascii", "ignore").decode()
    return "_".join(value.lower().replace("/", " ").replace("-", " ").split())


def numeric_with_report(series: pd.Series, column_name: str) -> tuple[pd.Series, dict]:
    """Convert source counts safely while reporting suppression and invalid text."""
    text = series.astype("string").str.strip()
    suppressed = text.isin(SUPPRESSION_SYMBOLS)
    converted = pd.to_numeric(text.mask(suppressed), errors="coerce")
    invalid = text.notna() & ~suppressed & converted.isna()
    return converted, {
        "column": column_name,
        "suppressed_or_blank": int(suppressed.sum()),
        "invalid_numeric_text": int(invalid.sum()),
    }


def load_structured_sheet(path: Path, sheet_name: str) -> pd.DataFrame:
    """Read IDs as strings and leave all transformations explicit."""
    return pd.read_excel(path, sheet_name=sheet_name, dtype=str)


def zscore(series: pd.Series) -> pd.Series:
    # Treat the 400-district analytical dataset as the full comparison population.
    standard_deviation = series.std(ddof=0)
    if standard_deviation == 0 or pd.isna(standard_deviation):
        raise ValueError(f"Cannot standardise {series.name}: zero or missing standard deviation")
    return (series - series.mean()) / standard_deviation


def add_anomaly_flags(frame: pd.DataFrame, column: str) -> tuple[pd.DataFrame, dict]:
    result = frame.copy()
    z_column = f"{column}_z"
    result[z_column] = zscore(result[column])
    result[f"{column}_z_anomaly"] = result[z_column].abs() > 2
    q1, q3 = result[column].quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    result[f"{column}_iqr_anomaly"] = (result[column] < lower) | (result[column] > upper)
    result[f"{column}_any_anomaly"] = result[f"{column}_z_anomaly"] | result[f"{column}_iqr_anomaly"]
    return result, {"q1": q1, "q3": q3, "iqr": iqr, "lower": lower, "upper": upper}


def build_analysis_dataset() -> tuple[pd.DataFrame, dict]:
    demography_raw = load_structured_sheet(DEMOGRAPHY_FILE, "CSV-Demografie")
    employment_raw = load_structured_sheet(EMPLOYMENT_FILE, "CSV-Erwerbsstatus")

    quality = {
        "demography_source_rows": len(demography_raw),
        "employment_source_rows": len(employment_raw),
        "demography_source_duplicates": int(demography_raw.duplicated(subset=["_RS", "Berichtszeitpunkt"]).sum()),
        "employment_source_duplicates": int(employment_raw.duplicated(subset=["_RS", "Berichtszeitpunkt"]).sum()),
    }

    demographic_columns = {
        "Berichtszeitpunkt": "reference_date",
        "_RS": "region_id",
        "Name": "region_name",
        "Regionalebene": "geographic_level",
        "0_Insgesamt_": "population",
        "Alter_infr__09": "age_67_74",
        "Alter_infr__10": "age_75_plus",
    }
    employment_columns = {
        "Berichtszeitpunkt": "reference_date",
        "_RS": "region_id",
        "Name": "region_name",
        "Regionalebene": "geographic_level",
        "ERWERBSTAT_KURZ_STP": "employment_status_population",
        "ERWERBSTAT_KURZ_STP__1": "labour_force",
        "ERWERBSTAT_KURZ_STP__11": "employed",
        "ERWERBSTAT_KURZ_STP__12": "unemployed",
        "ERWERBSTAT_KURZ_STP__2": "not_in_labour_force",
    }
    demography = demography_raw[list(demographic_columns)].rename(columns=demographic_columns).copy()
    employment = employment_raw[list(employment_columns)].rename(columns=employment_columns).copy()

    demography = demography.loc[demography["geographic_level"] == DISTRICT_LEVEL].copy()
    employment = employment.loc[employment["geographic_level"] == DISTRICT_LEVEL].copy()
    quality["demography_district_rows"] = len(demography)
    quality["employment_district_rows"] = len(employment)

    conversion_reports = []
    for frame, columns in [
        (demography, ["population", "age_67_74", "age_75_plus"]),
        (employment, ["employment_status_population", "labour_force", "employed", "unemployed", "not_in_labour_force"]),
    ]:
        for column in columns:
            frame[column], report = numeric_with_report(frame[column], column)
            conversion_reports.append(report)
    quality["numeric_conversion"] = conversion_reports

    for frame_name, frame in [("demography", demography), ("employment", employment)]:
        if frame.duplicated(subset=["region_id", "reference_date"]).any():
            raise ValueError(f"Duplicate district keys remain in {frame_name}")
        if frame["region_id"].isna().any() or frame["region_name"].isna().any():
            raise ValueError(f"Missing merge keys in {frame_name}")

    merged = demography.merge(
        employment,
        on=["region_id", "reference_date"],
        how="outer",
        suffixes=("_demography", "_employment"),
        indicator=True,
        validate="one_to_one",
    )
    quality["merge_status"] = merged["_merge"].value_counts().to_dict()
    unmatched = merged.loc[merged["_merge"] != "both", ["region_id", "_merge"]]
    if not unmatched.empty:
        raise ValueError(f"Unmatched district keys: {unmatched.to_dict('records')}")
    name_mismatches = merged["region_name_demography"] != merged["region_name_employment"]
    quality["region_name_mismatches"] = int(name_mismatches.sum())
    if name_mismatches.any():
        raise ValueError("Region names differ across source tables")

    analysis = merged.drop(columns=["_merge", "region_name_employment", "geographic_level_employment"]).rename(
        columns={"region_name_demography": "region_name", "geographic_level_demography": "geographic_level"}
    )
    required_counts = ["population", "age_67_74", "age_75_plus", "labour_force", "employed", "unemployed"]
    quality["rows_missing_required_counts"] = int(analysis[required_counts].isna().any(axis=1).sum())
    if quality["rows_missing_required_counts"]:
        raise ValueError("Required district-level counts contain suppression or missing values")

    if (analysis[required_counts] < 0).any().any():
        raise ValueError("Negative population counts found")
    if (analysis["labour_force"] <= 0).any() or (analysis["population"] <= 0).any():
        raise ValueError("Non-positive denominator found")
    if (analysis["employed"] + analysis["unemployed"] - analysis["labour_force"]).abs().max() > 20:
        raise ValueError("Employment components differ unexpectedly from labour force totals")

    analysis["age_67_plus"] = analysis["age_67_74"] + analysis["age_75_plus"]
    analysis["share_67_plus"] = analysis["age_67_plus"] / analysis["population"] * 100
    analysis["unemployment_rate"] = analysis["unemployed"] / analysis["labour_force"] * 100
    for column in ["share_67_plus", "unemployment_rate"]:
        if not analysis[column].between(0, 100).all():
            raise ValueError(f"{column} outside 0–100")

    analysis, demographic_iqr = add_anomaly_flags(analysis, "share_67_plus")
    analysis, labour_iqr = add_anomaly_flags(analysis, "unemployment_rate")
    analysis = analysis.rename(columns={"share_67_plus_z": "demographic_pressure_z", "unemployment_rate_z": "labour_pressure_z"})
    analysis["pressure_score"] = (analysis["demographic_pressure_z"] + analysis["labour_pressure_z"]) / 2
    analysis["any_anomaly"] = analysis[[
        "share_67_plus_z_anomaly", "share_67_plus_iqr_anomaly",
        "unemployment_rate_z_anomaly", "unemployment_rate_iqr_anomaly",
    ]].any(axis=1)
    analysis["federal_state_code"] = analysis["region_id"].str[:2]
    analysis["federal_state_name"] = analysis["federal_state_code"].map(FEDERAL_STATES)
    if analysis["federal_state_name"].isna().any():
        raise ValueError("Unknown federal-state code found")

    quality["demographic_iqr_bounds"] = demographic_iqr
    quality["labour_iqr_bounds"] = labour_iqr
    quality["final_rows"] = len(analysis)
    return analysis.sort_values("region_id").reset_index(drop=True), quality


def save_figures(frame: pd.DataFrame) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(frame["share_67_plus"], bins=20, edgecolor="white")
    ax.set(title="Distribution of the Share Aged 67+ Across German Districts", xlabel="Population aged 67+ (%)", ylabel="Number of districts")
    fig.tight_layout(); fig.savefig(FIGURES_DIR / "share_67_plus_distribution.png", dpi=300); plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(frame["share_67_plus"], frame["unemployment_rate"], alpha=0.7)
    flagged = frame[frame["any_anomaly"]]
    ax.scatter(flagged["share_67_plus"], flagged["unemployment_rate"], marker="x", label="Flagged by z-score or IQR")
    ax.set(title="Ageing and Labour-Market Pressure at District Level", xlabel="Population aged 67+ (%)", ylabel="Census unemployment rate (%)")
    ax.legend(); fig.tight_layout(); fig.savefig(FIGURES_DIR / "ageing_vs_unemployment.png", dpi=300); plt.close(fig)

    top = frame.nlargest(15, "pressure_score").sort_values("pressure_score")
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.barh(top["region_name"], top["pressure_score"])
    ax.set(title="Top 15 Districts by Demographic-Labour Screening Score", xlabel="Screening score (mean of two z-scores)", ylabel="")
    fig.tight_layout(); fig.savefig(FIGURES_DIR / "top_15_pressure_score.png", dpi=300); plt.close(fig)

    comparison = pd.DataFrame({
        "Demographic z-score": [frame["share_67_plus_z_anomaly"].sum()],
        "Demographic IQR": [frame["share_67_plus_iqr_anomaly"].sum()],
        "Labour z-score": [frame["unemployment_rate_z_anomaly"].sum()],
        "Labour IQR": [frame["unemployment_rate_iqr_anomaly"].sum()],
    }).T
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(comparison.index, comparison[0]); ax.set(title="Anomaly Flags by Indicator and Method", ylabel="Number of districts")
    ax.tick_params(axis="x", rotation=20); fig.tight_layout(); fig.savefig(FIGURES_DIR / "anomaly_method_counts.png", dpi=300); plt.close(fig)


def save_outputs(frame: pd.DataFrame) -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    frame.to_csv(PROCESSED_DIR / "regional_indicators_clean.csv", index=False)
    with sqlite3.connect(PROCESSED_DIR / "regional_analysis.db") as connection:
        frame.to_sql("regional_indicators", connection, if_exists="replace", index=False)


def main() -> None:
    frame, quality = build_analysis_dataset()
    save_outputs(frame)
    save_figures(frame)
    print(pd.Series(quality, dtype=object).to_string())
    print("\nTop screening scores:\n", frame.nlargest(10, "pressure_score")[["region_name", "share_67_plus", "unemployment_rate", "pressure_score"]].to_string(index=False))


if __name__ == "__main__":
    main()
