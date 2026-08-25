# Regional Demographic & Labour-Market Pressure in Germany

This project uses official German Zensus 2022 regional data to examine demographic ageing and labour-market conditions across Germany's 400 districts. The analysis checks data quality, compares regional patterns, flags unusual observations, and uses a simple screening score to summarise two indicators.

## Key Result

Demographic ageing and census unemployment vary substantially across German districts but are only weakly related (**r = -0.221**). This suggests that the two indicators capture different dimensions of regional structure rather than one common pattern. This is a descriptive result, not a causal claim.

![Ageing and census unemployment across German districts](figures/ageing_vs_unemployment.png)

## Overview

Regional demographic and labour-market conditions matter for public planning, but they should not be reduced to a single unexplained ranking. This project keeps the two indicators visible, checks their source data carefully, and uses statistical methods that can be explained and reproduced.

## Research Questions

1. How much do demographic and labour-market indicators vary across German districts?
2. Which districts show unusual combinations of ageing and labour-market pressure?
3. Which observations are flagged by simple statistical rules?
4. Do z-score and IQR rules identify similar observations?
5. Can two standardised indicators provide a useful exploratory screening measure?

## Data

The analysis uses two Zensus 2022 workbooks published by the Statistical Offices of the Federation and the Länder:

- `Regionaltabelle_Demografie.xlsx`, sheet `CSV-Demografie`
- `Regionaltabelle_Bildung_Erwerbstaetigkeit.xlsx`, sheet `CSV-Erwerbsstatus`

Both refer to 15 May 2022. Each structured sheet contains 12,439 observations at several geographic levels. The analysis selects the 400 districts labelled `Stadtkreis/kreisfreie Stadt/Landkreis` and merges them using the Amtlicher Regionalschlüssel (ARS) and reference date. The workbooks identify [Zensus 2022](https://www.zensus2022.de/) as the official source.

The demographic table has age bands for 60–66, 67–74, and 75+, so an exact age-65-plus measure cannot be calculated. The project uses the directly observed share aged 67+. Labour-market pressure is represented by the census unemployed share of the labour force (`Erwerbslose / Erwerbspersonen`). This census measure is not necessarily identical to an administrative unemployment rate.

## Project Workflow

Raw data → inspection → cleaning → validation → district filtering → one-to-one merge → derived indicators → descriptive analysis → anomaly screening → SQL analysis

## Methods

- Python, pandas, NumPy, and matplotlib
- SQLite and SQL
- descriptive statistics and Pearson correlation
- z-score anomaly screening with `|z| > 2`
- IQR screening with 1.5 times the interquartile range
- standardisation and an equal-weight screening score

The project does not use a predictive model. The questions are descriptive, and the available data are cross-sectional.

## Data Quality

The generated [inspection report](data_inspection_report.md) lists every workbook sheet and profiles all structured `CSV-*` sheets. The main checks and issues were:

- ARS values contain leading zeros, so they are read and stored as strings.
- Each workbook contains several geographic levels. The analysis filters to districts before merging to avoid double counting.
- Employment tables use `/` for suppressed low counts. Demographic tables may use `.`. These symbols are treated as missing, never as zero.
- Employment estimates are rounded to multiples of ten, so displayed components may differ slightly from totals.
- Demographic component counts use the Cell-Key Method for privacy protection and may not add exactly to published totals.
- The selected district-level fields contain no missing or suppressed required values.
- Both source subsets contain 400 district rows, no duplicate district-date keys, and all 400 keys merge one-to-one with matching region names.

## Key Findings

- The mean district share aged 67+ is **19.39%**. It ranges from **13.27%** in München, Landeshauptstadt to **25.84%** in Spree-Neiße.
- The mean census unemployment rate is **6.06%**. It ranges from **3.63%** in Erzgebirgskreis to **12.28%** in Bremerhaven, Stadt.
- The two indicators have a weak negative district-level correlation (**r = -0.221**). This does not imply that one affects the other.
- The highest Demographic-Labour Screening Scores are observed in Bremerhaven, Stadt (**1.999**), Uckermark (**1.958**), and Mansfeld-Südharz (**1.939**). Their scores come from different combinations of the two inputs.
- At least one anomaly rule flags **35 districts**. A flag is a reason to inspect an observation, not evidence that it is wrong.

## Demographic-Labour Screening Score

The two indicators are converted to z-scores so they can be compared on the same scale. Higher values mean more demographic or labour-market pressure. The calculation is:

`pressure_score = (demographic_pressure_z + labour_pressure_z) / 2`

The internal column remains `pressure_score` to keep the data pipeline stable. In the analysis it is described as the **Demographic-Labour Screening Score**. Equal weights were chosen because they are simple and transparent, not because they are empirically optimal.

The score is an exploratory comparison tool. It is not predictive, causal, official, or a validated policy index.

## Anomaly Detection

For the share aged 67+, the z-score rule flags 19 districts and the IQR rule flags 4. For unemployment, the z-score rule flags 17 districts and the IQR rule flags 10. Every IQR flag is also a z-score flag for the same indicator, so the IQR rule is more conservative in these data.

Statistical anomalies can reflect genuine regional differences, source characteristics, or data problems. The pipeline therefore retains flagged observations instead of deleting them automatically.

## Limitations

- The data refer to one date and cannot show trends or establish causality.
- District-level results hide differences within districts.
- The source age bands support a 67+ indicator, not exactly 65+.
- Census employment definitions, rounding, and suppression affect comparisons with administrative statistics.
- Privacy protection means demographic components may not sum exactly to totals.
- The Screening Score uses only two indicators and equal weights. Its ranking depends on indicator definitions, scaling, and geographic level.
- Federal-state SQL results are unweighted averages of district values, not official state rates.

## Repository Structure

```text
german-regional-pressure-analysis/
├── data/
│   ├── raw/                         # unchanged local source workbooks
│   └── processed/
│       ├── regional_indicators_clean.csv
│       └── regional_analysis.db
├── figures/
│   ├── ageing_vs_unemployment.png
│   ├── anomaly_method_counts.png
│   ├── share_67_plus_distribution.png
│   └── top_15_pressure_score.png
├── notebooks/
│   └── regional_analysis.ipynb
├── sql/
│   └── analysis_queries.sql
├── src/
│   ├── data_processing.py
│   └── inspect_raw_data.py
├── data_inspection_report.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Reproduction

1. Clone the repository and enter the project directory.
2. Place the two original workbooks in `data/raw/` using the filenames listed above.
3. Create a virtual environment and run `pip install -r requirements.txt`.
4. Run `python src/inspect_raw_data.py` to rebuild the inspection report.
5. Run `python src/data_processing.py` to rebuild the processed CSV, SQLite database, and figures.
6. From the project root, open `jupyter notebook notebooks/regional_analysis.ipynb` and run all cells.

Raw workbooks are not modified. They are excluded by `.gitignore`; the processed CSV, notebook, and figures remain available for public review. The SQLite database is reproducible and also ignored by default.

## Data Source

Statistical Offices of the Federation and the Länder, *Zensus 2022 – Regional Tables: Demography; Education and Employment*, reference date 15 May 2022. Source and methodology links are included in the supplied workbooks: [www.zensus2022.de](https://www.zensus2022.de/).
