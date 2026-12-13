# KiCad Hardware Workspace

This directory separates learning exercises from future phone hardware designs.

- learning/led_indicator/: beginner circuit brief, BOM and SPICE netlist.
- phone/: reserved for reviewed phone subsystem schematics; currently no production design is approved.
- libraries/: do not vendor third-party symbol/footprint libraries until exact upstream revision and license are recorded. Use KiCad's built-in libraries or official library repositories.
- manufacturing/: generated outputs only after review; never commit unreviewed Gerbers as production-ready.

## Design release gates
1. Requirements and interface voltage/current confirmed.
2. Exact component manufacturer part numbers and datasheets recorded.
3. Symbol, footprint, pin map and 3D model cross-checked.
4. ERC and DRC reviewed, including rule exceptions.
5. Power, thermal, RF, EMC and safety reviews completed as applicable.
6. Gerber/drill/BOM/CPL outputs regenerated from the reviewed source revision.
7. Prototype measurements recorded before claiming functionality.
