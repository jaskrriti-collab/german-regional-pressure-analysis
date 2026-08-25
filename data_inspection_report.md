# Raw Data Inspection Report

This report is generated without modifying the source workbooks. Structured `CSV-*` sheets are inspected in detail because the publisher explicitly provides them for machine processing; layout and metadata sheets are inventoried separately.

## File inventory

### `Regionaltabelle_Bildung_Erwerbstaetigkeit.xlsx`

- Type: Excel Open XML workbook (`.xlsx`)
- Size: 28,096,453 bytes
- Sheets (24): `['Titel Bildung+Erwerbstätigkeit', 'Impressum', 'Erläuterungen zur Methodik', 'Klassenstufe', 'Schulform', 'Höchster Schulabschluss', 'Höchster berufl. Abschluss', 'Erwerbsstatus', 'ET Alter', 'ET Höchst. berufl. Abschl.', 'ET Stellung im Beruf', 'ET Beruf (Hauptgr. ISCO-08)', 'ET Wirtschaftszweig', 'Erläuterung zu CSV-Tabellen', 'CSV-Klassenstufe', 'CSV-Schulform', 'CSV-Hoechster_Schulabschluss', 'CSV-Hoechster_berufl_Abschluss', 'CSV-Erwerbsstatus', 'CSV-ET_Alter', 'CSV-ET_Hoechst_berufl_Abschl', 'CSV-ET_Stellung_im_Beruf', 'CSV-ET_Beruf_Hauptgr_ISCO08', 'CSV-ET_Wirtschaftszweig']`
- Sheet dimensions:

  - `Titel Bildung+Erwerbstätigkeit`: 1 rows × 1 columns
  - `Impressum`: 27 rows × 3 columns
  - `Erläuterungen zur Methodik`: 128 rows × 3 columns
  - `Klassenstufe`: 12,775 rows × 15 columns
  - `Schulform`: 12,774 rows × 27 columns
  - `Höchster Schulabschluss`: 12,775 rows × 27 columns
  - `Höchster berufl. Abschluss`: 12,775 rows × 33 columns
  - `Erwerbsstatus`: 12,620 rows × 18 columns
  - `ET Alter`: 12,619 rows × 27 columns
  - `ET Höchst. berufl. Abschl.`: 12,620 rows × 21 columns
  - `ET Stellung im Beruf`: 12,621 rows × 21 columns
  - `ET Beruf (Hauptgr. ISCO-08)`: 12,619 rows × 36 columns
  - `ET Wirtschaftszweig`: 12,620 rows × 42 columns
  - `Erläuterung zu CSV-Tabellen`: 266 rows × 4 columns
  - `CSV-Klassenstufe`: 12,440 rows × 16 columns
  - `CSV-Schulform`: 12,440 rows × 28 columns
  - `CSV-Hoechster_Schulabschluss`: 12,440 rows × 28 columns
  - `CSV-Hoechster_berufl_Abschluss`: 12,440 rows × 34 columns
  - `CSV-Erwerbsstatus`: 12,440 rows × 19 columns
  - `CSV-ET_Alter`: 12,440 rows × 28 columns
  - `CSV-ET_Hoechst_berufl_Abschl`: 12,440 rows × 22 columns
  - `CSV-ET_Stellung_im_Beruf`: 12,440 rows × 22 columns
  - `CSV-ET_Beruf_Hauptgr_ISCO08`: 12,440 rows × 37 columns
  - `CSV-ET_Wirtschaftszweig`: 12,440 rows × 43 columns

### Detailed structured-sheet inspection

#### `CSV-Klassenstufe`

- Dimensions: **12,439 rows × 16 columns**
- Imported dtypes: {'object': 16} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 122406}`
- Numeric-looking columns imported as text: `['SCHUELER_KLSS_STP', 'SCHUELER_KLSS_STP__M', 'SCHUELER_KLSS_STP__W', 'SCHUELER_KLSS_STP__1', 'SCHUELER_KLSS_STP__1_M', 'SCHUELER_KLSS_STP__1_W', 'SCHUELER_KLSS_STP__2', 'SCHUELER_KLSS_STP__2_M', 'SCHUELER_KLSS_STP__2_W', 'SCHUELER_KLSS_STP__3', 'SCHUELER_KLSS_STP__3_M', 'SCHUELER_KLSS_STP__3_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'SCHUELER_KLSS_STP': 899, 'SCHUELER_KLSS_STP__M': 696, 'SCHUELER_KLSS_STP__W': 684, 'SCHUELER_KLSS_STP__1': 595, 'SCHUELER_KLSS_STP__1_M': 436, 'SCHUELER_KLSS_STP__1_W': 431, 'SCHUELER_KLSS_STP__2': 689, 'SCHUELER_KLSS_STP__2_M': 529, 'SCHUELER_KLSS_STP__2_W': 507, 'SCHUELER_KLSS_STP__3': 404, 'SCHUELER_KLSS_STP__3_M': 273, 'SCHUELER_KLSS_STP__3_W': 288}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | SCHUELER_KLSS_STP | SCHUELER_KLSS_STP__M | SCHUELER_KLSS_STP__W | SCHUELER_KLSS_STP__1 | SCHUELER_KLSS_STP__1_M | SCHUELER_KLSS_STP__1_W | SCHUELER_KLSS_STP__2 | SCHUELER_KLSS_STP__2_M | SCHUELER_KLSS_STP__2_W | SCHUELER_KLSS_STP__3 | SCHUELER_KLSS_STP__3_M | SCHUELER_KLSS_STP__3_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 8903210 | 4535760 | 4367440 | 3048380 | 1563090 | 1485290 | 4490590 | 2324170 | 2166410 | 1364240 | 648500 | 715740 |
| 20220515 | 01 | Schleswig-Holstein | Land | 320020 | 162860 | 157170 | 109240 | 54930 | 54310 | 161070 | 83850 | 77220 | 49710 | 24080 | 25630 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 10380 | 5010 | 5370 | 3530 | 1540 | 1990 | 5030 | 2700 | 2330 | 1820 | 770 | 1060 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 10380 | 5010 | 5370 | 3530 | 1540 | 1990 | 5030 | 2700 | 2330 | 1820 | 770 | 1060 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 24340 | 12270 | 12070 | 8770 | 4180 | 4590 | 11180 | 5810 | 5360 | 4400 | 2280 | 2120 |

#### `CSV-Schulform`

- Dimensions: **12,439 rows × 28 columns**
- Imported dtypes: {'object': 28} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 265522}`
- Numeric-looking columns imported as text: `['SCHUELER_SCH_STP', 'SCHUELER_SCH_STP__M', 'SCHUELER_SCH_STP__W', 'SCHUELER_SCH_STP__1', 'SCHUELER_SCH_STP__1_M', 'SCHUELER_SCH_STP__1_W', 'SCHUELER_SCH_STP__2', 'SCHUELER_SCH_STP__2_M', 'SCHUELER_SCH_STP__2_W', 'SCHUELER_SCH_STP__3', 'SCHUELER_SCH_STP__3_M', 'SCHUELER_SCH_STP__3_W', 'SCHUELER_SCH_STP__4', 'SCHUELER_SCH_STP__4_M', 'SCHUELER_SCH_STP__4_W', 'SCHUELER_SCH_STP__5', 'SCHUELER_SCH_STP__5_M', 'SCHUELER_SCH_STP__5_W', 'SCHUELER_SCH_STP__6', 'SCHUELER_SCH_STP__6_M', 'SCHUELER_SCH_STP__6_W', 'SCHUELER_SCH_STP__7', 'SCHUELER_SCH_STP__7_M', 'SCHUELER_SCH_STP__7_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'SCHUELER_SCH_STP': 899, 'SCHUELER_SCH_STP__M': 696, 'SCHUELER_SCH_STP__W': 684, 'SCHUELER_SCH_STP__1': 590, 'SCHUELER_SCH_STP__1_M': 434, 'SCHUELER_SCH_STP__1_W': 415, 'SCHUELER_SCH_STP__2': 155, 'SCHUELER_SCH_STP__2_M': 118, 'SCHUELER_SCH_STP__2_W': 87, 'SCHUELER_SCH_STP__3': 258, 'SCHUELER_SCH_STP__3_M': 175, 'SCHUELER_SCH_STP__3_W': 164, 'SCHUELER_SCH_STP__4': 225, 'SCHUELER_SCH_STP__4_M': 163, 'SCHUELER_SCH_STP__4_W': 131, 'SCHUELER_SCH_STP__5': 401, 'SCHUELER_SCH_STP__5_M': 290, 'SCHUELER_SCH_STP__5_W': 272, 'SCHUELER_SCH_STP__6': 299, 'SCHUELER_SCH_STP__6_M': 220, 'SCHUELER_SCH_STP__6_W': 208, 'SCHUELER_SCH_STP__7': 551, 'SCHUELER_SCH_STP__7_M': 384, 'SCHUELER_SCH_STP__7_W': 402}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | SCHUELER_SCH_STP | SCHUELER_SCH_STP__M | SCHUELER_SCH_STP__W | SCHUELER_SCH_STP__1 | SCHUELER_SCH_STP__1_M | SCHUELER_SCH_STP__1_W | SCHUELER_SCH_STP__2 | SCHUELER_SCH_STP__2_M | SCHUELER_SCH_STP__2_W | SCHUELER_SCH_STP__3 | SCHUELER_SCH_STP__3_M | SCHUELER_SCH_STP__3_W | SCHUELER_SCH_STP__4 | SCHUELER_SCH_STP__4_M | SCHUELER_SCH_STP__4_W | SCHUELER_SCH_STP__5 | SCHUELER_SCH_STP__5_M | SCHUELER_SCH_STP__5_W | SCHUELER_SCH_STP__6 | SCHUELER_SCH_STP__6_M | SCHUELER_SCH_STP__6_W | SCHUELER_SCH_STP__7 | SCHUELER_SCH_STP__7_M | SCHUELER_SCH_STP__7_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 8903210 | 4535760 | 4367440 | 3032840 | 1544800 | 1488040 | 231240 | 147510 | 83730 | 547630 | 281850 | 265780 | 406890 | 234300 | 172590 | 1251780 | 654260 | 597520 | 838360 | 433100 | 405260 | 2594470 | 1239950 | 1354530 |
| 20220515 | 01 | Schleswig-Holstein | Land | 320020 | 162860 | 157170 | 105520 | 52830 | 52690 | 5670 | 3860 | 1800 | 32220 | 16810 | 15410 | 6360 | 3710 | 2660 | 16560 | 8850 | 7710 | 60870 | 31740 | 29130 | 92810 | 45050 | 47760 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 10380 | 5010 | 5370 | 3320 | 1380 | 1940 | 340 | 270 | / | 800 | 340 | 460 | 290 | / | / | 620 | 390 | 230 | 1980 | 1100 | 880 | 3040 | 1360 | 1680 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 10380 | 5010 | 5370 | 3320 | 1380 | 1940 | 340 | 270 | / | 800 | 340 | 460 | 290 | / | / | 620 | 390 | 230 | 1980 | 1100 | 880 | 3040 | 1360 | 1680 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 24340 | 12270 | 12070 | 8280 | 3910 | 4370 | 310 | / | / | 2110 | 1140 | 970 | 610 | 430 | / | 1090 | 560 | 540 | 4250 | 2500 | 1760 | 7690 | 3580 | 4110 |

#### `CSV-Hoechster_Schulabschluss`

- Dimensions: **12,439 rows × 28 columns**
- Imported dtypes: {'object': 28} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 241982}`
- Numeric-looking columns imported as text: `['SCHULABS_STP', 'SCHULABS_STP__M', 'SCHULABS_STP__W', 'SCHULABS_STP__1', 'SCHULABS_STP__1_M', 'SCHULABS_STP__1_W', 'SCHULABS_STP__2', 'SCHULABS_STP__2_M', 'SCHULABS_STP__2_W', 'SCHULABS_STP__21', 'SCHULABS_STP__21_M', 'SCHULABS_STP__21_W', 'SCHULABS_STP__22', 'SCHULABS_STP__22_M', 'SCHULABS_STP__22_W', 'SCHULABS_STP__23', 'SCHULABS_STP__23_M', 'SCHULABS_STP__23_W', 'SCHULABS_STP__24', 'SCHULABS_STP__24_M', 'SCHULABS_STP__24_W', 'SCHULABS_STP__3', 'SCHULABS_STP__3_M', 'SCHULABS_STP__3_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'SCHULABS_STP': 1734, 'SCHULABS_STP__M': 1408, 'SCHULABS_STP__W': 1445, 'SCHULABS_STP__1': 572, 'SCHULABS_STP__1_M': 407, 'SCHULABS_STP__1_W': 423, 'SCHULABS_STP__2': 1704, 'SCHULABS_STP__2_M': 1362, 'SCHULABS_STP__2_W': 1388, 'SCHULABS_STP__21': 1257, 'SCHULABS_STP__21_M': 946, 'SCHULABS_STP__21_W': 941, 'SCHULABS_STP__22': 554, 'SCHULABS_STP__22_M': 395, 'SCHULABS_STP__22_W': 424, 'SCHULABS_STP__23': 1160, 'SCHULABS_STP__23_M': 841, 'SCHULABS_STP__23_W': 942, 'SCHULABS_STP__24': 1301, 'SCHULABS_STP__24_M': 1006, 'SCHULABS_STP__24_W': 1005, 'SCHULABS_STP__3': 724, 'SCHULABS_STP__3_M': 530, 'SCHULABS_STP__3_W': 517}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | SCHULABS_STP | SCHULABS_STP__M | SCHULABS_STP__W | SCHULABS_STP__1 | SCHULABS_STP__1_M | SCHULABS_STP__1_W | SCHULABS_STP__2 | SCHULABS_STP__2_M | SCHULABS_STP__2_W | SCHULABS_STP__21 | SCHULABS_STP__21_M | SCHULABS_STP__21_W | SCHULABS_STP__22 | SCHULABS_STP__22_M | SCHULABS_STP__22_W | SCHULABS_STP__23 | SCHULABS_STP__23_M | SCHULABS_STP__23_W | SCHULABS_STP__24 | SCHULABS_STP__24_M | SCHULABS_STP__24_W | SCHULABS_STP__3 | SCHULABS_STP__3_M | SCHULABS_STP__3_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 69439520 | 33935090 | 35504430 | 2813250 | 1422300 | 1390950 | 61858550 | 30104900 | 31753650 | 17172040 | 8652130 | 8519900 | 3779610 | 1785730 | 1993880 | 16669970 | 7509090 | 9160880 | 24236930 | 12157950 | 12078980 | 4767730 | 2407880 | 2359840 |
| 20220515 | 01 | Schleswig-Holstein | Land | 2471870 | 1199960 | 1271920 | 103560 | 52520 | 51040 | 2251490 | 1087370 | 1164120 | 658140 | 333050 | 325080 | 18010 | 7670 | 10340 | 769770 | 345130 | 424640 | 805570 | 401520 | 404050 | 116820 | 60060 | 56760 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 80000 | 39400 | 40600 | 3590 | 1750 | 1830 | 71000 | 34810 | 36190 | 19680 | 9330 | 10350 | 340 | / | 230 | 20330 | 9370 | 10960 | 30650 | 16000 | 14650 | 5410 | 2830 | 2580 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 80000 | 39400 | 40600 | 3590 | 1750 | 1830 | 71000 | 34810 | 36190 | 19680 | 9330 | 10350 | 340 | / | 230 | 20330 | 9370 | 10960 | 30650 | 16000 | 14650 | 5410 | 2830 | 2580 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 212690 | 103790 | 108900 | 8570 | 4480 | 4090 | 190440 | 92530 | 97910 | 42060 | 20930 | 21140 | 1060 | 440 | 620 | 48090 | 21480 | 26610 | 99230 | 49690 | 49540 | 13680 | 6780 | 6900 |

#### `CSV-Hoechster_berufl_Abschluss`

- Dimensions: **12,439 rows × 34 columns**
- Imported dtypes: {'object': 34} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 311519}`
- Numeric-looking columns imported as text: `['BERUFABS_AUSF_STP', 'BERUFABS_AUSF_STP__M', 'BERUFABS_AUSF_STP__W', 'BERUFABS_AUSF_STP__1', 'BERUFABS_AUSF_STP__1_M', 'BERUFABS_AUSF_STP__1_W', 'BERUFABS_AUSF_STP__11', 'BERUFABS_AUSF_STP__11_M', 'BERUFABS_AUSF_STP__11_W', 'BERUFABS_AUSF_STP__12', 'BERUFABS_AUSF_STP__12_M', 'BERUFABS_AUSF_STP__12_W', 'BERUFABS_AUSF_STP__13', 'BERUFABS_AUSF_STP__13_M', 'BERUFABS_AUSF_STP__13_W', 'BERUFABS_AUSF_STP__14', 'BERUFABS_AUSF_STP__14_M', 'BERUFABS_AUSF_STP__14_W', 'BERUFABS_AUSF_STP__15', 'BERUFABS_AUSF_STP__15_M', 'BERUFABS_AUSF_STP__15_W', 'BERUFABS_AUSF_STP__16', 'BERUFABS_AUSF_STP__16_M', 'BERUFABS_AUSF_STP__16_W', 'BERUFABS_AUSF_STP__17', 'BERUFABS_AUSF_STP__17_M', 'BERUFABS_AUSF_STP__17_W', 'BERUFABS_AUSF_STP__2', 'BERUFABS_AUSF_STP__2_M', 'BERUFABS_AUSF_STP__2_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'BERUFABS_AUSF_STP': 1734, 'BERUFABS_AUSF_STP__M': 1408, 'BERUFABS_AUSF_STP__W': 1445, 'BERUFABS_AUSF_STP__1': 1614, 'BERUFABS_AUSF_STP__1_M': 1275, 'BERUFABS_AUSF_STP__1_W': 1286, 'BERUFABS_AUSF_STP__11': 1396, 'BERUFABS_AUSF_STP__11_M': 1053, 'BERUFABS_AUSF_STP__11_W': 1069, 'BERUFABS_AUSF_STP__12': 877, 'BERUFABS_AUSF_STP__12_M': 643, 'BERUFABS_AUSF_STP__12_W': 671, 'BERUFABS_AUSF_STP__13': 323, 'BERUFABS_AUSF_STP__13_M': 194, 'BERUFABS_AUSF_STP__13_W': 251, 'BERUFABS_AUSF_STP__14': 538, 'BERUFABS_AUSF_STP__14_M': 381, 'BERUFABS_AUSF_STP__14_W': 389, 'BERUFABS_AUSF_STP__15': 421, 'BERUFABS_AUSF_STP__15_M': 306, 'BERUFABS_AUSF_STP__15_W': 296, 'BERUFABS_AUSF_STP__16': 863, 'BERUFABS_AUSF_STP__16_M': 672, 'BERUFABS_AUSF_STP__16_W': 632, 'BERUFABS_AUSF_STP__17': 337, 'BERUFABS_AUSF_STP__17_M': 270, 'BERUFABS_AUSF_STP__17_W': 208, 'BERUFABS_AUSF_STP__2': 1258, 'BERUFABS_AUSF_STP__2_M': 926, 'BERUFABS_AUSF_STP__2_W': 970}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | BERUFABS_AUSF_STP | BERUFABS_AUSF_STP__M | BERUFABS_AUSF_STP__W | BERUFABS_AUSF_STP__1 | BERUFABS_AUSF_STP__1_M | BERUFABS_AUSF_STP__1_W | BERUFABS_AUSF_STP__11 | BERUFABS_AUSF_STP__11_M | BERUFABS_AUSF_STP__11_W | BERUFABS_AUSF_STP__12 | BERUFABS_AUSF_STP__12_M | BERUFABS_AUSF_STP__12_W | BERUFABS_AUSF_STP__13 | BERUFABS_AUSF_STP__13_M | BERUFABS_AUSF_STP__13_W | BERUFABS_AUSF_STP__14 | BERUFABS_AUSF_STP__14_M | BERUFABS_AUSF_STP__14_W | BERUFABS_AUSF_STP__15 | BERUFABS_AUSF_STP__15_M | BERUFABS_AUSF_STP__15_W | BERUFABS_AUSF_STP__16 | BERUFABS_AUSF_STP__16_M | BERUFABS_AUSF_STP__16_W | BERUFABS_AUSF_STP__17 | BERUFABS_AUSF_STP__17_M | BERUFABS_AUSF_STP__17_W | BERUFABS_AUSF_STP__2 | BERUFABS_AUSF_STP__2_M | BERUFABS_AUSF_STP__2_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 69439520 | 33935090 | 35504430 | 50579810 | 25154840 | 25424970 | 28067700 | 13961740 | 14105960 | 7338570 | 3428490 | 3910080 | 1147130 | 428410 | 718720 | 2786440 | 1336800 | 1449640 | 1918610 | 967990 | 950620 | 8175280 | 4311200 | 3864080 | 1146090 | 720210 | 425880 | 18859710 | 8780250 | 10079470 |
| 20220515 | 01 | Schleswig-Holstein | Land | 2471870 | 1199960 | 1271920 | 1884390 | 930530 | 953870 | 1224680 | 602090 | 622590 | 205060 | 90340 | 114720 | 5040 | 1790 | 3250 | 90660 | 44470 | 46190 | 53700 | 26180 | 27510 | 275680 | 147740 | 127940 | 29580 | 17920 | 11660 | 587480 | 269430 | 318050 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 80000 | 39400 | 40600 | 55910 | 28070 | 27840 | 33590 | 17070 | 16520 | 5840 | 2560 | 3280 | / | / | / | 4060 | 1980 | 2070 | 2530 | 1150 | 1380 | 9140 | 4860 | 4280 | 690 | 410 | 280 | 24090 | 11330 | 12760 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 80000 | 39400 | 40600 | 55910 | 28070 | 27840 | 33590 | 17070 | 16520 | 5840 | 2560 | 3280 | / | / | / | 4060 | 1980 | 2070 | 2530 | 1150 | 1380 | 9140 | 4860 | 4280 | 690 | 410 | 280 | 24090 | 11330 | 12760 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 212690 | 103790 | 108900 | 149880 | 73350 | 76530 | 80410 | 39280 | 41130 | 13520 | 5640 | 7880 | 400 | / | 270 | 13260 | 6200 | 7060 | 8960 | 4380 | 4580 | 28390 | 14770 | 13620 | 4940 | 2950 | 1990 | 62810 | 30430 | 32380 |

#### `CSV-Erwerbsstatus`

- Dimensions: **12,439 rows × 19 columns**
- Imported dtypes: {'object': 19} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 149287}`
- Numeric-looking columns imported as text: `['ERWERBSTAT_KURZ_STP', 'ERWERBSTAT_KURZ_STP__M', 'ERWERBSTAT_KURZ_STP__W', 'ERWERBSTAT_KURZ_STP__1', 'ERWERBSTAT_KURZ_STP__1_M', 'ERWERBSTAT_KURZ_STP__1_W', 'ERWERBSTAT_KURZ_STP__11', 'ERWERBSTAT_KURZ_STP__11_M', 'ERWERBSTAT_KURZ_STP__11_W', 'ERWERBSTAT_KURZ_STP__12', 'ERWERBSTAT_KURZ_STP__12_M', 'ERWERBSTAT_KURZ_STP__12_W', 'ERWERBSTAT_KURZ_STP__2', 'ERWERBSTAT_KURZ_STP__2_M', 'ERWERBSTAT_KURZ_STP__2_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'ERWERBSTAT_KURZ_STP': 1784, 'ERWERBSTAT_KURZ_STP__M': 1482, 'ERWERBSTAT_KURZ_STP__W': 1492, 'ERWERBSTAT_KURZ_STP__1': 1512, 'ERWERBSTAT_KURZ_STP__1_M': 1246, 'ERWERBSTAT_KURZ_STP__1_W': 1215, 'ERWERBSTAT_KURZ_STP__11': 1517, 'ERWERBSTAT_KURZ_STP__11_M': 1229, 'ERWERBSTAT_KURZ_STP__11_W': 1173, 'ERWERBSTAT_KURZ_STP__12': 558, 'ERWERBSTAT_KURZ_STP__12_M': 398, 'ERWERBSTAT_KURZ_STP__12_W': 389, 'ERWERBSTAT_KURZ_STP__2': 1502, 'ERWERBSTAT_KURZ_STP__2_M': 1126, 'ERWERBSTAT_KURZ_STP__2_W': 1212}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | ERWERBSTAT_KURZ_STP | ERWERBSTAT_KURZ_STP__M | ERWERBSTAT_KURZ_STP__W | ERWERBSTAT_KURZ_STP__1 | ERWERBSTAT_KURZ_STP__1_M | ERWERBSTAT_KURZ_STP__1_W | ERWERBSTAT_KURZ_STP__11 | ERWERBSTAT_KURZ_STP__11_M | ERWERBSTAT_KURZ_STP__11_W | ERWERBSTAT_KURZ_STP__12 | ERWERBSTAT_KURZ_STP__12_M | ERWERBSTAT_KURZ_STP__12_W | ERWERBSTAT_KURZ_STP__2 | ERWERBSTAT_KURZ_STP__2_M | ERWERBSTAT_KURZ_STP__2_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 80777360 | 39749650 | 41027710 | 43752890 | 22998690 | 20754200 | 41043450 | 21620300 | 19423150 | 2709440 | 1378390 | 1331050 | 37024470 | 16750960 | 20273520 |
| 20220515 | 01 | Schleswig-Holstein | Land | 2863040 | 1400600 | 1462440 | 1585560 | 823920 | 761640 | 1479240 | 773680 | 705550 | 106320 | 50240 | 56080 | 1277470 | 576670 | 700800 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 92070 | 45470 | 46600 | 52900 | 28410 | 24490 | 48070 | 26040 | 22030 | 4830 | 2360 | 2460 | 39170 | 17060 | 22110 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 92070 | 45470 | 46600 | 52900 | 28410 | 24490 | 48070 | 26040 | 22030 | 4830 | 2360 | 2460 | 39170 | 17060 | 22110 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 243430 | 119360 | 124070 | 139920 | 72500 | 67420 | 128800 | 67060 | 61740 | 11120 | 5440 | 5680 | 103510 | 46860 | 56650 |

#### `CSV-ET_Alter`

- Dimensions: **12,439 rows × 28 columns**
- Imported dtypes: {'object': 28} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 244091}`
- Numeric-looking columns imported as text: `['ET_ALTER_ERW', 'ET_ALTER_ERW__M', 'ET_ALTER_ERW__W', 'ET_ALTER_ERW__1', 'ET_ALTER_ERW__1_M', 'ET_ALTER_ERW__1_W', 'ET_ALTER_ERW__2', 'ET_ALTER_ERW__2_M', 'ET_ALTER_ERW__2_W', 'ET_ALTER_ERW__3', 'ET_ALTER_ERW__3_M', 'ET_ALTER_ERW__3_W', 'ET_ALTER_ERW__4', 'ET_ALTER_ERW__4_M', 'ET_ALTER_ERW__4_W', 'ET_ALTER_ERW__5', 'ET_ALTER_ERW__5_M', 'ET_ALTER_ERW__5_W', 'ET_ALTER_ERW__6', 'ET_ALTER_ERW__6_M', 'ET_ALTER_ERW__6_W', 'ET_ALTER_ERW__7', 'ET_ALTER_ERW__7_M', 'ET_ALTER_ERW__7_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'ET_ALTER_ERW': 1517, 'ET_ALTER_ERW__M': 1229, 'ET_ALTER_ERW__W': 1173, 'ET_ALTER_ERW__1': 390, 'ET_ALTER_ERW__1_M': 261, 'ET_ALTER_ERW__1_W': 261, 'ET_ALTER_ERW__2': 817, 'ET_ALTER_ERW__2_M': 628, 'ET_ALTER_ERW__2_W': 573, 'ET_ALTER_ERW__3': 851, 'ET_ALTER_ERW__3_M': 694, 'ET_ALTER_ERW__3_W': 636, 'ET_ALTER_ERW__4': 871, 'ET_ALTER_ERW__4_M': 675, 'ET_ALTER_ERW__4_W': 643, 'ET_ALTER_ERW__5': 944, 'ET_ALTER_ERW__5_M': 734, 'ET_ALTER_ERW__5_W': 716, 'ET_ALTER_ERW__6': 692, 'ET_ALTER_ERW__6_M': 527, 'ET_ALTER_ERW__6_W': 523, 'ET_ALTER_ERW__7': 356, 'ET_ALTER_ERW__7_M': 268, 'ET_ALTER_ERW__7_W': 219}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | ET_ALTER_ERW | ET_ALTER_ERW__M | ET_ALTER_ERW__W | ET_ALTER_ERW__1 | ET_ALTER_ERW__1_M | ET_ALTER_ERW__1_W | ET_ALTER_ERW__2 | ET_ALTER_ERW__2_M | ET_ALTER_ERW__2_W | ET_ALTER_ERW__3 | ET_ALTER_ERW__3_M | ET_ALTER_ERW__3_W | ET_ALTER_ERW__4 | ET_ALTER_ERW__4_M | ET_ALTER_ERW__4_W | ET_ALTER_ERW__5 | ET_ALTER_ERW__5_M | ET_ALTER_ERW__5_W | ET_ALTER_ERW__6 | ET_ALTER_ERW__6_M | ET_ALTER_ERW__6_W | ET_ALTER_ERW__7 | ET_ALTER_ERW__7_M | ET_ALTER_ERW__7_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 41043450 | 21620300 | 19423150 | 1150780 | 601230 | 549550 | 6694390 | 3535270 | 3159120 | 8758380 | 4707560 | 4050830 | 8344390 | 4339830 | 4004560 | 10566580 | 5473120 | 5093450 | 4503130 | 2359020 | 2144110 | 1025800 | 604270 | 421520 |
| 20220515 | 01 | Schleswig-Holstein | Land | 1479240 | 773680 | 705550 | 43090 | 22130 | 20960 | 233690 | 125380 | 108310 | 289520 | 154420 | 135110 | 299920 | 152410 | 147510 | 408580 | 209060 | 199520 | 165760 | 86740 | 79020 | 38680 | 23560 | 15120 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 48070 | 26040 | 22030 | 1190 | 660 | 540 | 11760 | 6150 | 5620 | 10040 | 5910 | 4130 | 8840 | 4630 | 4210 | 10530 | 5490 | 5030 | 4550 | 2500 | 2050 | 1160 | 710 | 450 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 48070 | 26040 | 22030 | 1190 | 660 | 540 | 11760 | 6150 | 5620 | 10040 | 5910 | 4130 | 8840 | 4630 | 4210 | 10530 | 5490 | 5030 | 4550 | 2500 | 2050 | 1160 | 710 | 450 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 128800 | 67060 | 61740 | 3900 | 1800 | 2100 | 31210 | 15830 | 15380 | 29990 | 16350 | 13640 | 22430 | 11980 | 10450 | 27330 | 13800 | 13530 | 11580 | 5790 | 5790 | 2360 | 1510 | 850 |

#### `CSV-ET_Hoechst_berufl_Abschl`

- Dimensions: **12,439 rows × 22 columns**
- Imported dtypes: {'object': 22} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 176945}`
- Numeric-looking columns imported as text: `['ET_BERUFABS_KURZ_STP', 'ET_BERUFABS_KURZ_STP__M', 'ET_BERUFABS_KURZ_STP__W', 'ET_BERUFABS_KURZ_STP__1', 'ET_BERUFABS_KURZ_STP__1_M', 'ET_BERUFABS_KURZ_STP__1_W', 'ET_BERUFABS_KURZ_STP__11', 'ET_BERUFABS_KURZ_STP__11_M', 'ET_BERUFABS_KURZ_STP__11_W', 'ET_BERUFABS_KURZ_STP__12', 'ET_BERUFABS_KURZ_STP__12_M', 'ET_BERUFABS_KURZ_STP__12_W', 'ET_BERUFABS_KURZ_STP__13', 'ET_BERUFABS_KURZ_STP__13_M', 'ET_BERUFABS_KURZ_STP__13_W', 'ET_BERUFABS_KURZ_STP__2', 'ET_BERUFABS_KURZ_STP__2_M', 'ET_BERUFABS_KURZ_STP__2_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'ET_BERUFABS_KURZ_STP': 1517, 'ET_BERUFABS_KURZ_STP__M': 1229, 'ET_BERUFABS_KURZ_STP__W': 1173, 'ET_BERUFABS_KURZ_STP__1': 1396, 'ET_BERUFABS_KURZ_STP__1_M': 1091, 'ET_BERUFABS_KURZ_STP__1_W': 1071, 'ET_BERUFABS_KURZ_STP__11': 1132, 'ET_BERUFABS_KURZ_STP__11_M': 892, 'ET_BERUFABS_KURZ_STP__11_W': 844, 'ET_BERUFABS_KURZ_STP__12': 772, 'ET_BERUFABS_KURZ_STP__12_M': 553, 'ET_BERUFABS_KURZ_STP__12_W': 598, 'ET_BERUFABS_KURZ_STP__13': 929, 'ET_BERUFABS_KURZ_STP__13_M': 723, 'ET_BERUFABS_KURZ_STP__13_W': 681, 'ET_BERUFABS_KURZ_STP__2': 930, 'ET_BERUFABS_KURZ_STP__2_M': 713, 'ET_BERUFABS_KURZ_STP__2_W': 660}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | ET_BERUFABS_KURZ_STP | ET_BERUFABS_KURZ_STP__M | ET_BERUFABS_KURZ_STP__W | ET_BERUFABS_KURZ_STP__1 | ET_BERUFABS_KURZ_STP__1_M | ET_BERUFABS_KURZ_STP__1_W | ET_BERUFABS_KURZ_STP__11 | ET_BERUFABS_KURZ_STP__11_M | ET_BERUFABS_KURZ_STP__11_W | ET_BERUFABS_KURZ_STP__12 | ET_BERUFABS_KURZ_STP__12_M | ET_BERUFABS_KURZ_STP__12_W | ET_BERUFABS_KURZ_STP__13 | ET_BERUFABS_KURZ_STP__13_M | ET_BERUFABS_KURZ_STP__13_W | ET_BERUFABS_KURZ_STP__2 | ET_BERUFABS_KURZ_STP__2_M | ET_BERUFABS_KURZ_STP__2_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 41043450 | 21620300 | 19423150 | 32508250 | 16930470 | 15577790 | 16703380 | 9010890 | 7692490 | 5493200 | 2514570 | 2978640 | 10311670 | 5405010 | 4906660 | 8535200 | 4689840 | 3845360 |
| 20220515 | 01 | Schleswig-Holstein | Land | 1479240 | 773680 | 705550 | 1208150 | 626120 | 582030 | 743730 | 394550 | 349180 | 143140 | 62970 | 80170 | 321270 | 168590 | 152680 | 271090 | 147570 | 123530 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 48070 | 26040 | 22030 | 35970 | 19160 | 16820 | 20040 | 11170 | 8870 | 3980 | 1830 | 2140 | 11950 | 6160 | 5800 | 12100 | 6890 | 5210 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 48070 | 26040 | 22030 | 35970 | 19160 | 16820 | 20040 | 11170 | 8870 | 3980 | 1830 | 2140 | 11950 | 6160 | 5800 | 12100 | 6890 | 5210 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 128800 | 67060 | 61740 | 97680 | 50070 | 47610 | 46570 | 24930 | 21640 | 9350 | 3730 | 5610 | 41770 | 21400 | 20360 | 31120 | 16990 | 14120 |

#### `CSV-ET_Stellung_im_Beruf`

- Dimensions: **12,439 rows × 22 columns**
- Imported dtypes: {'object': 22} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 191552}`
- Numeric-looking columns imported as text: `['ET_STELLGBERF_STP', 'ET_STELLGBERF_STP__M', 'ET_STELLGBERF_STP__W', 'ET_STELLGBERF_STP__1', 'ET_STELLGBERF_STP__1_M', 'ET_STELLGBERF_STP__1_W', 'ET_STELLGBERF_STP__2', 'ET_STELLGBERF_STP__2_M', 'ET_STELLGBERF_STP__2_W', 'ET_STELLGBERF_STP__3', 'ET_STELLGBERF_STP__3_M', 'ET_STELLGBERF_STP__3_W', 'ET_STELLGBERF_STP__4', 'ET_STELLGBERF_STP__4_M', 'ET_STELLGBERF_STP__4_W', 'ET_STELLGBERF_STP__5', 'ET_STELLGBERF_STP__5_M', 'ET_STELLGBERF_STP__5_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'ET_STELLGBERF_STP': 1517, 'ET_STELLGBERF_STP__M': 1229, 'ET_STELLGBERF_STP__W': 1173, 'ET_STELLGBERF_STP__1': 1453, 'ET_STELLGBERF_STP__1_M': 1157, 'ET_STELLGBERF_STP__1_W': 1108, 'ET_STELLGBERF_STP__2': 497, 'ET_STELLGBERF_STP__2_M': 349, 'ET_STELLGBERF_STP__2_W': 354, 'ET_STELLGBERF_STP__3': 478, 'ET_STELLGBERF_STP__3_M': 403, 'ET_STELLGBERF_STP__3_W': 247, 'ET_STELLGBERF_STP__4': 416, 'ET_STELLGBERF_STP__4_M': 315, 'ET_STELLGBERF_STP__4_W': 262, 'ET_STELLGBERF_STP__5': 175, 'ET_STELLGBERF_STP__5_M': 102, 'ET_STELLGBERF_STP__5_W': 130}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | ET_STELLGBERF_STP | ET_STELLGBERF_STP__M | ET_STELLGBERF_STP__W | ET_STELLGBERF_STP__1 | ET_STELLGBERF_STP__1_M | ET_STELLGBERF_STP__1_W | ET_STELLGBERF_STP__2 | ET_STELLGBERF_STP__2_M | ET_STELLGBERF_STP__2_W | ET_STELLGBERF_STP__3 | ET_STELLGBERF_STP__3_M | ET_STELLGBERF_STP__3_W | ET_STELLGBERF_STP__4 | ET_STELLGBERF_STP__4_M | ET_STELLGBERF_STP__4_W | ET_STELLGBERF_STP__5 | ET_STELLGBERF_STP__5_M | ET_STELLGBERF_STP__5_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 41043450 | 21620300 | 19423150 | 35132960 | 18139580 | 16993380 | 2103550 | 1047550 | 1056000 | 1937420 | 1381460 | 555960 | 1598100 | 940120 | 657990 | 271420 | 111600 | 159820 |
| 20220515 | 01 | Schleswig-Holstein | Land | 1479240 | 773680 | 705550 | 1243640 | 630530 | 613110 | 85660 | 46740 | 38920 | 83730 | 59110 | 24610 | 56440 | 33410 | 23030 | 9770 | 3890 | 5890 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 48070 | 26040 | 22030 | 40790 | 21710 | 19090 | 3240 | 1870 | 1360 | 2140 | 1450 | 690 | 1840 | 990 | 850 | / | / | / |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 48070 | 26040 | 22030 | 40790 | 21710 | 19090 | 3240 | 1870 | 1360 | 2140 | 1450 | 690 | 1840 | 990 | 850 | / | / | / |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 128800 | 67060 | 61740 | 110400 | 56060 | 54340 | 8870 | 4780 | 4090 | 5020 | 3530 | 1480 | 3990 | 2480 | 1510 | 530 | / | 320 |

#### `CSV-ET_Beruf_Hauptgr_ISCO08`

- Dimensions: **12,439 rows × 37 columns**
- Imported dtypes: {'object': 37} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 344861}`
- Numeric-looking columns imported as text: `['ET_BERUFSKLSS_HGISCO_STP', 'ET_BERUFSKLSS_HGISCO_STP__M', 'ET_BERUFSKLSS_HGISCO_STP__W', 'ET_BERUFSKLSS_HGISCO_STP__1', 'ET_BERUFSKLSS_HGISCO_STP__1_M', 'ET_BERUFSKLSS_HGISCO_STP__1_W', 'ET_BERUFSKLSS_HGISCO_STP__2', 'ET_BERUFSKLSS_HGISCO_STP__2_M', 'ET_BERUFSKLSS_HGISCO_STP__2_W', 'ET_BERUFSKLSS_HGISCO_STP__3', 'ET_BERUFSKLSS_HGISCO_STP__3_M', 'ET_BERUFSKLSS_HGISCO_STP__3_W', 'ET_BERUFSKLSS_HGISCO_STP__4', 'ET_BERUFSKLSS_HGISCO_STP__4_M', 'ET_BERUFSKLSS_HGISCO_STP__4_W', 'ET_BERUFSKLSS_HGISCO_STP__5', 'ET_BERUFSKLSS_HGISCO_STP__5_M', 'ET_BERUFSKLSS_HGISCO_STP__5_W', 'ET_BERUFSKLSS_HGISCO_STP__6', 'ET_BERUFSKLSS_HGISCO_STP__6_M', 'ET_BERUFSKLSS_HGISCO_STP__6_W', 'ET_BERUFSKLSS_HGISCO_STP__7', 'ET_BERUFSKLSS_HGISCO_STP__7_M', 'ET_BERUFSKLSS_HGISCO_STP__7_W', 'ET_BERUFSKLSS_HGISCO_STP__8', 'ET_BERUFSKLSS_HGISCO_STP__8_M', 'ET_BERUFSKLSS_HGISCO_STP__8_W', 'ET_BERUFSKLSS_HGISCO_STP__9', 'ET_BERUFSKLSS_HGISCO_STP__9_M', 'ET_BERUFSKLSS_HGISCO_STP__9_W', 'ET_BERUFSKLSS_HGISCO_STP__0', 'ET_BERUFSKLSS_HGISCO_STP__0_M', 'ET_BERUFSKLSS_HGISCO_STP__0_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'ET_BERUFSKLSS_HGISCO_STP': 1517, 'ET_BERUFSKLSS_HGISCO_STP__M': 1229, 'ET_BERUFSKLSS_HGISCO_STP__W': 1173, 'ET_BERUFSKLSS_HGISCO_STP__1': 466, 'ET_BERUFSKLSS_HGISCO_STP__1_M': 382, 'ET_BERUFSKLSS_HGISCO_STP__1_W': 256, 'ET_BERUFSKLSS_HGISCO_STP__2': 883, 'ET_BERUFSKLSS_HGISCO_STP__2_M': 651, 'ET_BERUFSKLSS_HGISCO_STP__2_W': 665, 'ET_BERUFSKLSS_HGISCO_STP__3': 888, 'ET_BERUFSKLSS_HGISCO_STP__3_M': 666, 'ET_BERUFSKLSS_HGISCO_STP__3_W': 689, 'ET_BERUFSKLSS_HGISCO_STP__4': 711, 'ET_BERUFSKLSS_HGISCO_STP__4_M': 448, 'ET_BERUFSKLSS_HGISCO_STP__4_W': 602, 'ET_BERUFSKLSS_HGISCO_STP__5': 763, 'ET_BERUFSKLSS_HGISCO_STP__5_M': 496, 'ET_BERUFSKLSS_HGISCO_STP__5_W': 635, 'ET_BERUFSKLSS_HGISCO_STP__6': 266, 'ET_BERUFSKLSS_HGISCO_STP__6_M': 230, 'ET_BERUFSKLSS_HGISCO_STP__6_W': 106, 'ET_BERUFSKLSS_HGISCO_STP__7': 730, 'ET_BERUFSKLSS_HGISCO_STP__7_M': 707, 'ET_BERUFSKLSS_HGISCO_STP__7_W': 253, 'ET_BERUFSKLSS_HGISCO_STP__8': 539, 'ET_BERUFSKLSS_HGISCO_STP__8_M': 501, 'ET_BERUFSKLSS_HGISCO_STP__8_W': 198, 'ET_BERUFSKLSS_HGISCO_STP__9': 596, 'ET_BERUFSKLSS_HGISCO_STP__9_M': 412, 'ET_BERUFSKLSS_HGISCO_STP__9_W': 454, 'ET_BERUFSKLSS_HGISCO_STP__0': 127, 'ET_BERUFSKLSS_HGISCO_STP__0_M': 118, 'ET_BERUFSKLSS_HGISCO_STP__0_W': 34}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | ET_BERUFSKLSS_HGISCO_STP | ET_BERUFSKLSS_HGISCO_STP__M | ET_BERUFSKLSS_HGISCO_STP__W | ET_BERUFSKLSS_HGISCO_STP__1 | ET_BERUFSKLSS_HGISCO_STP__1_M | ET_BERUFSKLSS_HGISCO_STP__1_W | ET_BERUFSKLSS_HGISCO_STP__2 | ET_BERUFSKLSS_HGISCO_STP__2_M | ET_BERUFSKLSS_HGISCO_STP__2_W | ET_BERUFSKLSS_HGISCO_STP__3 | ET_BERUFSKLSS_HGISCO_STP__3_M | ET_BERUFSKLSS_HGISCO_STP__3_W | ET_BERUFSKLSS_HGISCO_STP__4 | ET_BERUFSKLSS_HGISCO_STP__4_M | ET_BERUFSKLSS_HGISCO_STP__4_W | ET_BERUFSKLSS_HGISCO_STP__5 | ET_BERUFSKLSS_HGISCO_STP__5_M | ET_BERUFSKLSS_HGISCO_STP__5_W | ET_BERUFSKLSS_HGISCO_STP__6 | ET_BERUFSKLSS_HGISCO_STP__6_M | ET_BERUFSKLSS_HGISCO_STP__6_W | ET_BERUFSKLSS_HGISCO_STP__7 | ET_BERUFSKLSS_HGISCO_STP__7_M | ET_BERUFSKLSS_HGISCO_STP__7_W | ET_BERUFSKLSS_HGISCO_STP__8 | ET_BERUFSKLSS_HGISCO_STP__8_M | ET_BERUFSKLSS_HGISCO_STP__8_W | ET_BERUFSKLSS_HGISCO_STP__9 | ET_BERUFSKLSS_HGISCO_STP__9_M | ET_BERUFSKLSS_HGISCO_STP__9_W | ET_BERUFSKLSS_HGISCO_STP__0 | ET_BERUFSKLSS_HGISCO_STP__0_M | ET_BERUFSKLSS_HGISCO_STP__0_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 41043450 | 21620300 | 19423150 | 1877040 | 1286840 | 590190 | 9039670 | 4460450 | 4579220 | 8777610 | 4032330 | 4745280 | 4883780 | 1703160 | 3180620 | 5758410 | 2087500 | 3670910 | 554230 | 436290 | 117940 | 4707970 | 4183130 | 524840 | 2297230 | 1936600 | 360630 | 2996300 | 1360720 | 1635590 | 151210 | 133280 | 17930 |
| 20220515 | 01 | Schleswig-Holstein | Land | 1479240 | 773680 | 705550 | 68230 | 46090 | 22140 | 282830 | 135370 | 147460 | 322460 | 144680 | 177770 | 182980 | 67650 | 115330 | 243620 | 92430 | 151190 | 31590 | 24970 | 6630 | 158520 | 143230 | 15290 | 71580 | 61190 | 10380 | 105480 | 47690 | 57790 | 11950 | 10380 | 1570 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 48070 | 26040 | 22030 | 2160 | 1440 | 710 | 10330 | 4840 | 5490 | 8770 | 4090 | 4690 | 5490 | 3040 | 2460 | 8110 | 3340 | 4770 | 470 | 380 | / | 4680 | 4010 | 670 | 2310 | 1850 | 460 | 4970 | 2420 | 2550 | 780 | 620 | / |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 48070 | 26040 | 22030 | 2160 | 1440 | 710 | 10330 | 4840 | 5490 | 8770 | 4090 | 4690 | 5490 | 3040 | 2460 | 8110 | 3340 | 4770 | 470 | 380 | / | 4680 | 4010 | 670 | 2310 | 1850 | 460 | 4970 | 2420 | 2550 | 780 | 620 | / |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 128800 | 67060 | 61740 | 4880 | 3260 | 1610 | 35450 | 17330 | 18120 | 27140 | 11720 | 15420 | 13770 | 5440 | 8340 | 20880 | 9580 | 11300 | 1000 | 740 | 260 | 10200 | 9260 | 940 | 4660 | 4070 | 590 | 9640 | 4720 | 4920 | 1160 | 930 | 240 |

#### `CSV-ET_Wirtschaftszweig`

- Dimensions: **12,439 rows × 43 columns**
- Imported dtypes: {'object': 43} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'/': 403788}`
- Numeric-looking columns imported as text: `['ET_WIRTSZWG_STP', 'ET_WIRTSZWG_STP__M', 'ET_WIRTSZWG_STP__W', 'ET_WIRTSZWG_STP__1', 'ET_WIRTSZWG_STP__1_M', 'ET_WIRTSZWG_STP__1_W', 'ET_WIRTSZWG_STP__2', 'ET_WIRTSZWG_STP__2_M', 'ET_WIRTSZWG_STP__2_W', 'ET_WIRTSZWG_STP__21', 'ET_WIRTSZWG_STP__21_M', 'ET_WIRTSZWG_STP__21_W', 'ET_WIRTSZWG_STP__22', 'ET_WIRTSZWG_STP__22_M', 'ET_WIRTSZWG_STP__22_W', 'ET_WIRTSZWG_STP__23', 'ET_WIRTSZWG_STP__23_M', 'ET_WIRTSZWG_STP__23_W', 'ET_WIRTSZWG_STP__3', 'ET_WIRTSZWG_STP__3_M', 'ET_WIRTSZWG_STP__3_W', 'ET_WIRTSZWG_STP__31', 'ET_WIRTSZWG_STP__31_M', 'ET_WIRTSZWG_STP__31_W', 'ET_WIRTSZWG_STP__32', 'ET_WIRTSZWG_STP__32_M', 'ET_WIRTSZWG_STP__32_W', 'ET_WIRTSZWG_STP__33', 'ET_WIRTSZWG_STP__33_M', 'ET_WIRTSZWG_STP__33_W', 'ET_WIRTSZWG_STP__34', 'ET_WIRTSZWG_STP__34_M', 'ET_WIRTSZWG_STP__34_W', 'ET_WIRTSZWG_STP__35', 'ET_WIRTSZWG_STP__35_M', 'ET_WIRTSZWG_STP__35_W', 'ET_WIRTSZWG_STP__36', 'ET_WIRTSZWG_STP__36_M', 'ET_WIRTSZWG_STP__36_W']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, 'ET_WIRTSZWG_STP': 1517, 'ET_WIRTSZWG_STP__M': 1229, 'ET_WIRTSZWG_STP__W': 1173, 'ET_WIRTSZWG_STP__1': 319, 'ET_WIRTSZWG_STP__1_M': 271, 'ET_WIRTSZWG_STP__1_W': 171, 'ET_WIRTSZWG_STP__2': 1017, 'ET_WIRTSZWG_STP__2_M': 902, 'ET_WIRTSZWG_STP__2_W': 568, 'ET_WIRTSZWG_STP__21': 917, 'ET_WIRTSZWG_STP__21_M': 800, 'ET_WIRTSZWG_STP__21_W': 511, 'ET_WIRTSZWG_STP__22': 268, 'ET_WIRTSZWG_STP__22_M': 237, 'ET_WIRTSZWG_STP__22_W': 115, 'ET_WIRTSZWG_STP__23': 563, 'ET_WIRTSZWG_STP__23_M': 526, 'ET_WIRTSZWG_STP__23_W': 230, 'ET_WIRTSZWG_STP__3': 1374, 'ET_WIRTSZWG_STP__3_M': 1017, 'ET_WIRTSZWG_STP__3_W': 1095, 'ET_WIRTSZWG_STP__31': 767, 'ET_WIRTSZWG_STP__31_M': 538, 'ET_WIRTSZWG_STP__31_W': 601, 'ET_WIRTSZWG_STP__32': 652, 'ET_WIRTSZWG_STP__32_M': 550, 'ET_WIRTSZWG_STP__32_W': 360, 'ET_WIRTSZWG_STP__33': 399, 'ET_WIRTSZWG_STP__33_M': 260, 'ET_WIRTSZWG_STP__33_W': 283, 'ET_WIRTSZWG_STP__34': 539, 'ET_WIRTSZWG_STP__34_M': 413, 'ET_WIRTSZWG_STP__34_W': 385, 'ET_WIRTSZWG_STP__35': 584, 'ET_WIRTSZWG_STP__35_M': 411, 'ET_WIRTSZWG_STP__35_W': 427, 'ET_WIRTSZWG_STP__36': 988, 'ET_WIRTSZWG_STP__36_M': 616, 'ET_WIRTSZWG_STP__36_W': 858}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | ET_WIRTSZWG_STP | ET_WIRTSZWG_STP__M | ET_WIRTSZWG_STP__W | ET_WIRTSZWG_STP__1 | ET_WIRTSZWG_STP__1_M | ET_WIRTSZWG_STP__1_W | ET_WIRTSZWG_STP__2 | ET_WIRTSZWG_STP__2_M | ET_WIRTSZWG_STP__2_W | ET_WIRTSZWG_STP__21 | ET_WIRTSZWG_STP__21_M | ET_WIRTSZWG_STP__21_W | ET_WIRTSZWG_STP__22 | ET_WIRTSZWG_STP__22_M | ET_WIRTSZWG_STP__22_W | ET_WIRTSZWG_STP__23 | ET_WIRTSZWG_STP__23_M | ET_WIRTSZWG_STP__23_W | ET_WIRTSZWG_STP__3 | ET_WIRTSZWG_STP__3_M | ET_WIRTSZWG_STP__3_W | ET_WIRTSZWG_STP__31 | ET_WIRTSZWG_STP__31_M | ET_WIRTSZWG_STP__31_W | ET_WIRTSZWG_STP__32 | ET_WIRTSZWG_STP__32_M | ET_WIRTSZWG_STP__32_W | ET_WIRTSZWG_STP__33 | ET_WIRTSZWG_STP__33_M | ET_WIRTSZWG_STP__33_W | ET_WIRTSZWG_STP__34 | ET_WIRTSZWG_STP__34_M | ET_WIRTSZWG_STP__34_W | ET_WIRTSZWG_STP__35 | ET_WIRTSZWG_STP__35_M | ET_WIRTSZWG_STP__35_W | ET_WIRTSZWG_STP__36 | ET_WIRTSZWG_STP__36_M | ET_WIRTSZWG_STP__36_W |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 41043450 | 21620300 | 19423150 | 789010 | 534090 | 254920 | 10918190 | 8314380 | 2603810 | 7474610 | 5470160 | 2004450 | 621050 | 482110 | 138940 | 2822530 | 2362100 | 460430 | 29336250 | 12771840 | 16564410 | 5680900 | 2579050 | 3101850 | 4236320 | 2994020 | 1242300 | 1436460 | 680300 | 756170 | 2873890 | 1552690 | 1321200 | 2995040 | 1399860 | 1595190 | 12113630 | 3565930 | 8547710 |
| 20220515 | 01 | Schleswig-Holstein | Land | 1479240 | 773680 | 705550 | 50420 | 34920 | 15510 | 332100 | 256590 | 75510 | 188870 | 136380 | 52490 | 16370 | 13100 | 3270 | 126860 | 107110 | 19750 | 1096710 | 482170 | 614540 | 267940 | 122400 | 145550 | 148870 | 108210 | 40670 | 57860 | 26040 | 31820 | 82730 | 48350 | 34380 | 137240 | 69430 | 67810 | 402070 | 107750 | 294320 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 48070 | 26040 | 22030 | 740 | 520 | 220 | 9760 | 7280 | 2480 | 6560 | 4690 | 1870 | 490 | 390 | / | 2710 | 2200 | 510 | 37580 | 18250 | 19330 | 9260 | 4610 | 4650 | 5680 | 4400 | 1280 | 1240 | 550 | 680 | 2850 | 1750 | 1100 | 3990 | 2130 | 1860 | 14560 | 4810 | 9750 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 48070 | 26040 | 22030 | 740 | 520 | 220 | 9760 | 7280 | 2480 | 6560 | 4690 | 1870 | 490 | 390 | / | 2710 | 2200 | 510 | 37580 | 18250 | 19330 | 9260 | 4610 | 4650 | 5680 | 4400 | 1280 | 1240 | 550 | 680 | 2850 | 1750 | 1100 | 3990 | 2130 | 1860 | 14560 | 4810 | 9750 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 128800 | 67060 | 61740 | 1510 | 960 | 550 | 20440 | 15950 | 4490 | 11480 | 8600 | 2880 | 1010 | 880 | / | 7950 | 6470 | 1480 | 106850 | 50140 | 56700 | 20940 | 10470 | 10470 | 14320 | 10360 | 3960 | 4800 | 2620 | 2180 | 10030 | 6070 | 3960 | 15100 | 7770 | 7340 | 41660 | 12850 | 28810 |

### `Regionaltabelle_Demografie.xlsx`

- Type: Excel Open XML workbook (`.xlsx`)
- Size: 5,408,238 bytes
- Sheets (6): `['Titel Demografie', 'Impressum', 'Erläuterungen zur Methodik', 'Demografie', 'Erläuterung zu CSV-Tabellen', 'CSV-Demografie']`
- Sheet dimensions:

  - `Titel Demografie`: 1 rows × 1 columns
  - `Impressum`: 26 rows × 3 columns
  - `Erläuterungen zur Methodik`: 85 rows × 4 columns
  - `Demografie`: 12,777 rows × 30 columns
  - `Erläuterung zu CSV-Tabellen`: 47 rows × 4 columns
  - `CSV-Demografie`: 12,440 rows × 30 columns

### Detailed structured-sheet inspection

#### `CSV-Demografie`

- Dimensions: **12,439 rows × 30 columns**
- Imported dtypes: {'object': 30} (all columns are deliberately read as text during inspection to preserve leading zeros)
- Exact duplicate rows: **0**
- Duplicate region-date keys: **0**
- Likely identifier columns: `_RS, GESCHLECHT__1, GESCHLECHT__2`
- Likely region-name columns: `Name`
- Geographic levels: `{'Gemeinde': 10786, 'Gemeindeverband': 1207, 'Stadtkreis/kreisfreie Stadt/Landkreis': 400, 'Regierungsbezirk': 29, 'Land': 16, 'Bund': 1}`
- Special-symbol counts: `{'.': 11, '–': 8556}`
- Numeric-looking columns imported as text: `['0_Insgesamt_', 'GESCHLECHT__1', 'GESCHLECHT__2', 'Staatsange_kurz__1', 'Staatsange_kurz__2', 'Alter_infr__01', 'Alter_infr__02', 'Alter_infr__03', 'Alter_infr__04', 'Alter_infr__05', 'Alter_infr__06', 'Alter_infr__07', 'Alter_infr__08', 'Alter_infr__09', 'Alter_infr__10', 'Alter_infr__11', 'FAMSTND_KURZ__1', 'FAMSTND_KURZ__2', 'FAMSTND_KURZ__3', 'FAMSTND_KURZ__4', 'FAMSTND_KURZ__5', 'Einwanderungserf_ausf__2', 'Einwanderungserf_ausf__21', 'Einwanderungserf_ausf__22', 'Einwanderungserf_ausf__3', 'Einwanderungserf_ausf__1']`
- Missing values (only columns with missingness): `none`
- Unique-value counts: `{'Berichtszeitpunkt': 1, '_RS': 12439, 'Name': 11769, 'Regionalebene': 6, '0_Insgesamt_': 7282, 'GESCHLECHT__1': 5715, 'GESCHLECHT__2': 5739, 'Staatsange_kurz__1': 7088, 'Staatsange_kurz__2': 2790, 'Alter_infr__01': 1494, 'Alter_infr__02': 1522, 'Alter_infr__03': 1717, 'Alter_infr__04': 2113, 'Alter_infr__05': 1532, 'Alter_infr__06': 2118, 'Alter_infr__07': 3567, 'Alter_infr__08': 4562, 'Alter_infr__09': 2869, 'Alter_infr__10': 2710, 'Alter_infr__11': 2998, 'FAMSTND_KURZ__1': 5183, 'FAMSTND_KURZ__2': 5560, 'FAMSTND_KURZ__3': 2391, 'FAMSTND_KURZ__4': 2396, 'FAMSTND_KURZ__5': 892, 'Einwanderungserf_ausf__2': 3526, 'Einwanderungserf_ausf__21': 3309, 'Einwanderungserf_ausf__22': 1557, 'Einwanderungserf_ausf__3': 1189, 'Einwanderungserf_ausf__1': 6899}`

First rows:

| Berichtszeitpunkt | _RS | Name | Regionalebene | 0_Insgesamt_ | GESCHLECHT__1 | GESCHLECHT__2 | Staatsange_kurz__1 | Staatsange_kurz__2 | Alter_infr__01 | Alter_infr__02 | Alter_infr__03 | Alter_infr__04 | Alter_infr__05 | Alter_infr__06 | Alter_infr__07 | Alter_infr__08 | Alter_infr__09 | Alter_infr__10 | Alter_infr__11 | FAMSTND_KURZ__1 | FAMSTND_KURZ__2 | FAMSTND_KURZ__3 | FAMSTND_KURZ__4 | FAMSTND_KURZ__5 | Einwanderungserf_ausf__2 | Einwanderungserf_ausf__21 | Einwanderungserf_ausf__22 | Einwanderungserf_ausf__3 | Einwanderungserf_ausf__1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20220515 | 00 | Deutschland | Bund | 82719540 | 40674034 | 42045507 | 71806193 | 10913347 | 2295609 | 2390643 | 3072412 | 4527350 | 2281984 | 5170473 | 15614208 | 22926935 | 8158389 | 7118108 | 9163427 | 34765559 | 35181395 | 5687099 | 6355348 | 730137 | 18142064 | 15589690 | 2552372 | 1438808 | 63138669 |
| 20220515 | 01 | Schleswig-Holstein | Land | 2927542 | 1428581 | 1498962 | 2668988 | 258555 | 75193 | 80399 | 105410 | 161651 | 83418 | 179361 | 506327 | 830350 | 289147 | 259827 | 356457 | 1197086 | 1244415 | 209157 | 249151 | 27732 | 473967 | 408796 | 65167 | 36864 | 2416709 |
| 20220515 | 01001 | Flensburg, Stadt | Stadtkreis/kreisfreie Stadt/Landkreis | 95015 | 46834 | 48181 | 80294 | 14722 | 2587 | 2554 | 3149 | 4814 | 2444 | 9427 | 21279 | 23801 | 7872 | 7234 | 9855 | 47754 | 31308 | 5749 | 8709 | 1494 | 23516 | 20388 | 3131 | 1242 | 70262 |
| 20220515 | 010010000000 | Flensburg, Stadt | Gemeinde | 95015 | 46834 | 48181 | 80294 | 14722 | 2587 | 2554 | 3149 | 4814 | 2444 | 9427 | 21279 | 23801 | 7872 | 7234 | 9855 | 47754 | 31308 | 5749 | 8709 | 1494 | 23516 | 20388 | 3131 | 1242 | 70262 |
| 20220515 | 01002 | Kiel, Landeshauptstadt | Stadtkreis/kreisfreie Stadt/Landkreis | 249132 | 121818 | 127313 | 218560 | 30577 | 6698 | 6492 | 8294 | 11987 | 6175 | 24055 | 59979 | 62342 | 20353 | 18002 | 24749 | 130983 | 79206 | 14056 | 21361 | 3534 | 55074 | 46214 | 8858 | 3494 | 190565 |

## Interpretation for this project

- `_RS` is the Amtlicher Regionalschlüssel (ARS). It must remain a string because leading zeros encode geography and key lengths vary by geographic level.
- `Name` is the region-name field and `Regionalebene` identifies the geographic level.
- `Berichtszeitpunkt` is the reference date (`20220515`, i.e. 15 May 2022).
- Demographic variables are available in `CSV-Demografie`; age bands include 60–66, 67–74, and 75+, so an exact 65+ measure cannot be constructed.
- Labour variables are available in `CSV-Erwerbsstatus`, including labour force, employed, unemployed, and not-in-labour-force counts.
- `/` denotes suppressed low-count estimates in education/employment tables. `.` can denote demographic suppression according to the workbook methodology. Neither symbol should be interpreted as zero.
- Source notes say sample-based employment results are rounded to multiples of ten and suppressed for low cell counts. Demographic component counts are privacy-protected with the Cell-Key Method and may not sum exactly to totals.
- The same place can appear at multiple geographic levels, so mixing levels would create misleading duplicates and double counting. The analysis filters to districts before merging.
