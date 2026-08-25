"""Create a reproducible, read-only inventory of the supplied Excel workbooks."""

from __future__ import annotations

from pathlib import Path
import re

import pandas as pd
from openpyxl import load_workbook


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
REPORT_PATH = PROJECT_ROOT / "data_inspection_report.md"
SPECIAL_SYMBOLS = ("/", ".", "-", "–", "…")


def markdown_table(frame: pd.DataFrame, max_rows: int = 8) -> str:
    """Render a compact Markdown table without an extra dependency."""
    view = frame.head(max_rows).fillna("<missing>").astype(str)
    headers = [str(column).replace("|", "\\|") for column in view.columns]
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for row in view.itertuples(index=False, name=None):
        cells = [str(value).replace("|", "\\|").replace("\n", " ") for value in row]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def likely_numeric_text(series: pd.Series) -> bool:
    non_missing = series.dropna().astype(str).str.strip()
    if non_missing.empty:
        return False
    cleaned = non_missing[~non_missing.isin(SPECIAL_SYMBOLS)]
    return not cleaned.empty and pd.to_numeric(cleaned.str.replace(",", ".", regex=False), errors="coerce").notna().mean() >= 0.9


def inspect_structured_sheet(path: Path, sheet_name: str) -> list[str]:
    frame = pd.read_excel(path, sheet_name=sheet_name, dtype=str)
    duplicate_rows = int(frame.duplicated().sum())
    key_duplicates = int(frame.duplicated(subset=["_RS", "Berichtszeitpunkt"]).sum()) if {"_RS", "Berichtszeitpunkt"}.issubset(frame.columns) else 0
    numeric_text = [column for column in frame.columns if likely_numeric_text(frame[column]) and column not in {"_RS", "Berichtszeitpunkt"}]
    missing = frame.isna().sum()
    missing = missing[missing > 0].sort_values(ascending=False)
    symbols = {}
    for symbol in SPECIAL_SYMBOLS:
        count = int((frame.astype(str) == symbol).sum().sum())
        if count:
            symbols[symbol] = count
    region_levels = frame["Regionalebene"].value_counts(dropna=False).to_dict() if "Regionalebene" in frame else {}
    likely_id = [column for column in frame.columns if re.search(r"(^_RS$|schl|ars|ags|region.*id)", str(column), re.I)]
    likely_name = [column for column in frame.columns if re.search(r"name|bezeichnung", str(column), re.I)]
    lines = [
        f"#### `{sheet_name}`",
        "",
        f"- Dimensions: **{frame.shape[0]:,} rows × {frame.shape[1]:,} columns**",
        f"- Imported dtypes: {frame.dtypes.astype(str).value_counts().to_dict()} (all columns are deliberately read as text during inspection to preserve leading zeros)",
        f"- Exact duplicate rows: **{duplicate_rows:,}**",
        f"- Duplicate region-date keys: **{key_duplicates:,}**",
        f"- Likely identifier columns: `{', '.join(likely_id) or 'none'}`",
        f"- Likely region-name columns: `{', '.join(likely_name) or 'none'}`",
        f"- Geographic levels: `{region_levels}`",
        f"- Special-symbol counts: `{symbols or 'none'}`",
        f"- Numeric-looking columns imported as text: `{numeric_text}`",
        f"- Missing values (only columns with missingness): `{missing.to_dict() or 'none'}`",
        f"- Unique-value counts: `{frame.nunique(dropna=True).to_dict()}`",
        "",
        "First rows:",
        "",
        markdown_table(frame, 5),
        "",
    ]
    return lines


def main() -> None:
    workbooks = sorted(RAW_DIR.glob("*.xlsx"))
    if not workbooks:
        raise FileNotFoundError(f"No Excel files found in {RAW_DIR}")

    lines = [
        "# Raw Data Inspection Report",
        "",
        "This report is generated without modifying the source workbooks. Structured `CSV-*` sheets are inspected in detail because the publisher explicitly provides them for machine processing; layout and metadata sheets are inventoried separately.",
        "",
        "## File inventory",
        "",
    ]
    for path in workbooks:
        workbook = load_workbook(path, read_only=True, data_only=False)
        lines.extend([
            f"### `{path.name}`",
            "",
            f"- Type: Excel Open XML workbook (`.xlsx`)",
            f"- Size: {path.stat().st_size:,} bytes",
            f"- Sheets ({len(workbook.sheetnames)}): `{workbook.sheetnames}`",
            "- Sheet dimensions:",
            "",
        ])
        for sheet in workbook.worksheets:
            lines.append(f"  - `{sheet.title}`: {sheet.max_row:,} rows × {sheet.max_column:,} columns")
        lines.extend(["", "### Detailed structured-sheet inspection", ""])
        for sheet_name in workbook.sheetnames:
            if sheet_name.startswith("CSV-"):
                lines.extend(inspect_structured_sheet(path, sheet_name))

    lines.extend([
        "## Interpretation for this project",
        "",
        "- `_RS` is the Amtlicher Regionalschlüssel (ARS). It must remain a string because leading zeros encode geography and key lengths vary by geographic level.",
        "- `Name` is the region-name field and `Regionalebene` identifies the geographic level.",
        "- `Berichtszeitpunkt` is the reference date (`20220515`, i.e. 15 May 2022).",
        "- Demographic variables are available in `CSV-Demografie`; age bands include 60–66, 67–74, and 75+, so an exact 65+ measure cannot be constructed.",
        "- Labour variables are available in `CSV-Erwerbsstatus`, including labour force, employed, unemployed, and not-in-labour-force counts.",
        "- `/` denotes suppressed low-count estimates in education/employment tables. `.` can denote demographic suppression according to the workbook methodology. Neither symbol should be interpreted as zero.",
        "- Source notes say sample-based employment results are rounded to multiples of ten and suppressed for low cell counts. Demographic component counts are privacy-protected with the Cell-Key Method and may not sum exactly to totals.",
        "- The same place can appear at multiple geographic levels, so mixing levels would create misleading duplicates and double counting. The analysis filters to districts before merging.",
        "",
    ])
    REPORT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
