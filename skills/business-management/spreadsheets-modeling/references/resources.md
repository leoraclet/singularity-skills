# Spreadsheets and Modeling: resources

Selection rule: official/primary first; free and open source preferred; paid tools only when they are the industry standard, marked (paid).

## Official docs and standards
- [Excel functions (alphabetical)](https://support.microsoft.com/en-us/office/excel-functions-alphabetical-b3944572-255d-4efb-bb96-c6d90033e188) — official reference incl. XLOOKUP, LET, LAMBDA, GROUPBY.
- [Python in Excel availability](https://support.microsoft.com/en-us/office/python-in-excel-availability-781383e6-86b9-4156-84fb-93e786f7cab0) — which plans and platforms have it now.
- [Power Query documentation](https://learn.microsoft.com/en-us/power-query/) — connectors, M language, transformations.
- [LibreOffice Calc help](https://help.libreoffice.org/latest/en-US/text/scalc/main0000.html) — function reference and features.
- [Google Sheets function list](https://support.google.com/docs/table/25273) — incl. QUERY, LAMBDA, named functions.
- [OpenDocument (ODF) standard, OASIS](https://www.oasis-open.org/committees/office/) — the open format behind .ods.

## Tools
| Task | Tool | Notes (license / free tier / why) |
|---|---|---|
| Desktop spreadsheet | [LibreOffice Calc](https://www.libreoffice.org/) | MPL-2.0; dynamic-array functions since 24.8 |
| Industry-standard spreadsheet | Microsoft Excel | (paid); Power Query, Python in Excel, LAMBDA |
| Collaborative spreadsheet | Google Sheets | Free tier; best co-editing |
| Relational spreadsheet / small database | [Grist](https://github.com/gristlabs/grist-core) | Apache-2.0, active; typed columns, Python formulas, access rules |
| Write .xlsx from Python | [XlsxWriter](https://github.com/jmcnamara/XlsxWriter) | BSD-2-Clause, active; formats, charts, tables |
| Read/edit .xlsx from Python | [openpyxl](https://openpyxl.readthedocs.io/) | MIT; does not calculate formulas |
| Query CSV/xlsx with SQL | [DuckDB](https://github.com/duckdb/duckdb) | MIT, active; when data outgrows the sheet |
| Data analysis beyond the sheet | [pandas](https://github.com/pandas-dev/pandas) | BSD-3-Clause, active |

## MCP servers
Vet before installing (see `mcp-servers`); prefer the CLI via shell when it does the job.

| Task | Server | Maintainer / license / notes |
|---|---|---|
| Read/write .xlsx (sheets, formulas, pivots, charts) | [excel-mcp-server](https://github.com/haris-musa/excel-mcp-server) | Community, MIT, active; no Excel install needed; back up files before writes |

No official Microsoft or Google MCP server dedicated to spreadsheets as of Nov 2026; for Google Sheets use the Sheets API, for Excel online the Microsoft Graph API.

## Learning (books, courses, guides)
- [FAST Standard](https://www.fast-standard.org/) — free rules for flexible, auditable spreadsheet models.
- [ExcelJet](https://exceljet.net/) — clear function explanations and formula patterns.
- [EuSpRIG](https://eusprig.org/) — European Spreadsheet Risks Interest Group: research and horror stories on spreadsheet errors.
- [LibreOffice Calc Guide](https://books.libreoffice.org/en/) — official free user guides.

## Quick references and cheat sheets
- [Excel keyboard shortcuts](https://support.microsoft.com/en-us/office/keyboard-shortcuts-in-excel-1798d9d5-842a-42b8-9c99-9b7213f0040f) — official list (Windows and Mac).
- [Excel/Calc function equivalence (LibreOffice wiki)](https://help.libreoffice.org/latest/en-US/text/scalc/01/04060100.html) — functions by category in Calc.

## Communities / where experts answer
- [r/excel](https://www.reddit.com/r/excel/) — very active, formula help with solved flags.
- [Ask LibreOffice](https://ask.libreoffice.org/) — official Q&A for Calc.
- [Microsoft Tech Community, Excel](https://techcommunity.microsoft.com/category/excel) — product team announcements and Q&A.
