# Component Catalogue

catalog.csv is the source-of-truth seed for a component database. It contains generic learning records only; no supplier, MPN, datasheet, price, availability or footprint has been verified. Do not use it as a purchasing BOM.

Generate the local SQLite database with:

```sh
python scripts/build_component_db.py
```

Output: data/components/components.sqlite3 (generated locally; not tracked as source). The schema preserves provenance and verification status so that later component records can be audited.
