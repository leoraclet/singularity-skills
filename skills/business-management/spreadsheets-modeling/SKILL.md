---
name: spreadsheets-modeling
description: Expert spreadsheet work in Excel, LibreOffice Calc and Google Sheets — structured tables, XLOOKUP and INDEX/MATCH, dynamic arrays (FILTER, UNIQUE, SORT, LET, LAMBDA, GROUPBY), PivotTables, Power Query, data validation, named ranges, model layout (inputs, calculations, outputs), error checking, avoiding hardcodes, versioning, Python in Excel, and when to move to a database or Python. Use when building, auditing or fixing a spreadsheet model or tracker, writing or debugging formulas, cleaning and reshaping data in a sheet, making a pivot or dashboard, choosing between Excel, Calc and Sheets, or deciding a spreadsheet has outgrown itself. Mots-clés FR — tableur, feuille de calcul, formule Excel, RECHERCHEV, RECHERCHEX, tableau croisé dynamique, macro, mise en forme conditionnelle, classeur, liste déroulante, SOMME.SI, modèle de calcul
license: MIT
---

# Spreadsheets and Modeling

A spreadsheet is a program without tests: structure it so errors are visible. Financial model
content (3 statements, cash, valuation): `financial-planning-analysis`. Generating or editing
.xlsx files from code: openpyxl or XlsxWriter (`python-engineering`); recalculate in the
app before trusting values, as these libraries do not compute formulas. Statistics on the data: `data-analysis-statistics`. Relational storage:
`databases-sql`.

## 1. Layout rules (any model)

1. Separate sheets: **Inputs** (assumptions, one value per cell, labeled with unit and source),
   **Calc** (formulas only), **Outputs** (reports, charts), **Checks**, plus a **Cover/README**
   (purpose, owner, version, how to use, change log).
2. Time runs left to right in columns with one consistent period per column across all sheets;
   the same column = the same period everywhere.
3. One formula per row, copied across: no formula changes mid-row. If a period needs a different
   rule, use a flag row (e.g. `is_forecast`) inside the formula.
4. No hardcoded numbers inside formulas except true constants (12, 100, 1). `=B5*1.2` hides a
   VAT or growth assumption: put 20% in Inputs and reference it.
5. Color convention, stated on the cover: inputs blue font / pale yellow fill, formulas black,
   links to other sheets green. Lock and protect formula cells in shared files.
6. Flow top to bottom, left to right; avoid references to cells below or to the right when possible.
7. Units in labels (€k, %, days); signs consistent (costs positive and subtracted, or negative
   throughout; pick one).

## 2. Data as tables

- Raw data in one tidy table per entity: one header row, one record per row, one type per
  column, no merged cells, no blank rows, no subtotals inside. Format as an Excel Table
  (Ctrl+T) / Calc database range / Sheets table so ranges grow and formulas use names
  (`Sales[Amount]`).
- Dates as real dates, numbers as numbers (watch text-numbers from CSV imports: left-aligned,
  green triangle; fix with VALUE or import with column types). Check locale decimal separator
  (French: comma) and CSV delimiter (French Excel exports `;`).
- Dimensions (customer, product) in lookup tables with unique keys; never type a customer name
  twice in two spellings.

## 3. Formulas that hold up

| Need | Use | Avoid |
|---|---|---|
| Lookup | `XLOOKUP(key, keys, values, "not found")`; or `INDEX(values, MATCH(key, keys, 0))` | `VLOOKUP` with column index numbers (breaks on column insert), approximate match by accident |
| Conditional sums | `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` | Array-entered SUMPRODUCT chains when SUMIFS works |
| Filtered lists | `FILTER`, `UNIQUE`, `SORT`, `SORTBY` (spill) | Manual copy-paste of filtered data |
| Long formulas | `LET(name, expr, ..., result)` to name parts once | Repeating the same sub-expression 3 times |
| Reusable logic | `LAMBDA` saved as a named function | Copying a 300-char formula across workbooks |
| Group / pivot by formula | `GROUPBY`, `PIVOTBY` (Excel 365) or `QUERY` (Sheets) | Static pivots for numbers others reuse |
| Errors | `IFERROR` only around an expected error, with a visible fallback | Wrapping everything in IFERROR (hides real bugs) |
| Volatile | Avoid `INDIRECT`, `OFFSET`, `TODAY` in big models | They recalc constantly and break dependency tracing |

Spilled ranges: reference with `A2#`; leave room below; `#SPILL!` means something blocks it.
Use `SUMPRODUCT` or `MMULT` only when the reader can follow it; else add helper columns.
Helper columns are fine and auditable; a clever one-cell formula nobody can check is not.

## 4. Platform differences (verify current)

| Feature | Excel 365 | LibreOffice Calc | Google Sheets |
|---|---|---|---|
| XLOOKUP, FILTER, UNIQUE, SORT, LET | Yes | Yes since 24.8 | Yes |
| LAMBDA, named functions | Yes | No (open feature request; Basic/Python macros instead) | Yes (Named functions) |
| GROUPBY / PIVOTBY | Yes | No | Use QUERY or pivot tables |
| Power Query (Get & Transform) | Yes (Windows full, Mac partial) | No (use the Data menu, or Python) | No (Apps Script, connected sheets) |
| Python in cells | Python in Excel (`=PY()`) | Python macros (scripting) | Apps Script (JavaScript) |
| Real-time co-editing | Yes (OneDrive/SharePoint) | Limited | Best |

Files exchanged across platforms: test the formulas in the target app; dynamic array and LAMBDA
formulas may degrade to errors or `_xlfn.` prefixes in older versions.

**Python in Excel**: generally available for Microsoft 365 Business and Enterprise (Windows
first, then web and Mac; verify current availability and licensing on Microsoft's
"Python in Excel availability" page). Code runs in Microsoft's cloud with an Anaconda package
set, no local files or internet access from the code, and results return to the grid. Good for
pandas transforms, statistics and charts inside a shared workbook; not a replacement for a
local Python script when you need files, APIs or reproducibility.

## 5. PivotTables and Power Query

- Pivots only on a Table source; refresh after data changes (stale pivots are a top error);
  don't build formulas on pivot cells by address, use `GETPIVOTDATA` or a formula summary.
- Power Query for repeatable imports and cleaning: connect to folder/CSV/database, set types,
  unpivot months into rows, merge (join) on keys, load to a Table or the Data Model. Every step
  is recorded and rerunnable; prefer it over manual monthly copy-paste.
- Data Model / Power Pivot with DAX measures when several tables must relate; at that point
  consider Power BI or a database.

## 6. Validation and protection

- Data validation lists for categorical inputs (source = a Table column), number ranges for
  rates (0-100%), date ranges; input message stating the unit.
- Named ranges for key inputs (`VAT_rate`, `Start_date`), defined at workbook scope; list them on
  the cover. Delete broken names (`#REF!` in Name Manager).
- Protect structure and formula cells; never rely on protection as security (it is trivially removed).

## 7. Error checking

1. A **Checks** sheet: balance checks, totals that must match (sum of parts = total), no negative
   stock, row counts after import; one master check cell = 0 shown on the cover.
2. Trace precedents/dependents on key outputs; Formula auditing → Error checking; Inquire add-in
   or `Spreadsheet Compare` for version diffs (Excel); show formulas (Ctrl+`) to spot breaks in
   row consistency.
3. Search for hardcodes: Go To Special → Constants on Calc sheets should return only labels.
4. Sanity tests: set one input to zero or double it and check outputs move as expected.
5. Look for: ranges that stop short of the data, absolute/relative `$` mistakes after copying,
   links to external workbooks (Data → Edit Links), hidden rows/sheets, circular references.

## 8. Versioning and sharing

- One master file in a shared location with version history (SharePoint/OneDrive, Google Drive,
  Nextcloud); never `model_final_v3_REAL.xlsx` by email.
- File name with date and version (`plan-2027_v0.4_2026-11-28.xlsx`) when files must leave the
  system; change log row on the cover for each version.
- For models under git, store the logic in code or export key sheets to CSV for diffs; binary
  .xlsx diffs are unreadable.
- Strip personal data and hidden sheets before sending outside (Document Inspector).

## 9. When to leave the spreadsheet

Move to a database, Python or a BI tool when any of these holds:
- More than ~100k-1M rows, or recalculation takes more than a few seconds.
- Several people must write the same data concurrently with integrity rules → database or
  a relational sheet such as Grist / an app.
- The same transformation runs every month by hand → Power Query or a Python script.
- Results must be reproducible and reviewed → Python/R in git with tests.
- Data is personal or regulated and needs access control and audit trail (`gdpr-compliance`).
Keep the spreadsheet as the front end (inputs and reports) if users want it.

## 10. Traps

| Trap | Fix |
|---|---|
| Hardcoded number inside a formula | Move it to Inputs and reference it |
| VLOOKUP column index after inserting a column | XLOOKUP or INDEX/MATCH |
| IFERROR(…, 0) everywhere | Handle expected errors only; let others surface |
| Totals over a range that misses new rows | Tables or whole-column structured references |
| Merged cells in data | Center across selection; one header row |
| Dates stored as text, French vs US formats | Convert on import; check with ISNUMBER |
| Copy-paste monthly import | Power Query or script |
| No checks | Checks sheet with a master flag on the cover |

Curated tools, MCP servers, docs, and references: [references/resources.md](references/resources.md).

## Done when

Inputs, calculations, outputs and checks are separated; no hardcodes in calculation formulas;
each row uses one consistent formula; data lives in tables with typed columns; lookups use
XLOOKUP or INDEX/MATCH; the master check cell is zero; the file works in the recipient's
application; a version and change log are recorded; and you have stated whether the use case
should move to a database or code.
