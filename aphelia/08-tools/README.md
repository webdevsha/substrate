# 08 — Tools

Python scripts (openpyxl) that generate the three spreadsheets from the CSV ledgers, so a workbook can be rebuilt rather than hand-edited.

```bash
pip install openpyxl
python3 build_xlsx.py         # advisor candidates workbook
python3 build_p2_xlsx.py      # P2 buyer map
python3 build_buyers_xlsx.py  # who buys studies
```

Output paths in the scripts point at the original working folder; adjust the `wb.save(...)` line to write elsewhere.
