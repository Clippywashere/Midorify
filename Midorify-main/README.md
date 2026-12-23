# Midorify

GreenCity: a Waste Management and Recycling Monitoring System written in Python. It tracks waste collection, records recycling and produces environmental reports from a menu in the terminal.

## Requirements

Python 3.10 or newer. No extra packages are needed.

## How to run

From the project folder:

```
python src/main.py
```

## Features

| Menu | What you can do |
|---|---|
| Waste Collection Mgmt | Add, display, search and update records; list pending areas; view records by waste type |
| Recycling Mgmt | Record and update recycling; classify waste; see recyclable quantity, the area with the most waste and the recycling percentage |
| Environmental Analysis | Top 3 areas, total collected, most common category, average per area, recyclable vs non-recyclable, low recycling areas |
| Reports and Data Mgmt | Load saved records; area-wise waste report; environmental performance report |

## Getting started

1. Open **Waste Collection Mgmt** and add a record with status `Collected`.
2. Open **Recycling Mgmt** and record how much of it was recycled.
3. Open **Environmental Analysis** or **Reports and Data Mgmt** to see the results.

## Input rules

| Field | Rule |
|---|---|
| Record ID | `C` followed by at least 3 digits, such as `C001` |
| Area Name | 2 to 40 letters, numbers or spaces |
| Waste Type | Plastic, Paper, Metal, Glass, Organic or Other |
| Quantity | A number above 0, in kg |
| Date | `DD-MM-YYYY` |
| Status | `Collected` or `Pending` |

Only collected, recyclable waste can be recycled. You cannot recycle more than was collected, or date the recycling before the collection. A low recycling area is one that recycled less than 30% of its collected recyclable waste.

## Project structure

```
src/
  main.py                      main menu
  waste_mgmt.py                collection records and shared functions
  recycle.py                   recycling transactions
  environmental_analytics.py   analytics
  reports_and_data_mgmt.py     reports
  data/
    midori_records.csv         collection records
    recycling.json             recyclable records and recycling transactions
```

The environmental report is saved to `src/data/environmental_report.txt`.

Add and change data through the menus. Editing the data files by hand can cause errors.

## License

MIT. See [LICENSE.md](LICENSE.md).
