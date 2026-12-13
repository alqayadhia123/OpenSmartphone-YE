# LED Indicator — KiCad Beginner Exercise

**Purpose:** learn schematic capture → footprint assignment → PCB layout → ERC/DRC → Gerber export.

## Circuit brief
- Input: regulated 5 V DC bench supply.
- Series path: 330 Ω resistor and a red LED.
- Design assumption for the exercise only: LED forward voltage 2.0 V at room temperature.
- Nominal current estimate: (5.0 V - 2.0 V) / 330 Ω = 9.09 mA.
- Nominal resistor dissipation: I²R ≈ 27.3 mW; select a resistor with a suitable rating and derate it.
- Add a two-pin input connector and clearly mark polarity.

This is a low-voltage learning circuit, not a phone subsystem. Verify the actual LED datasheet, supply tolerance, resistor tolerance, polarity and ratings before assembly.

## Build in KiCad
1. Create a new project named OSYE_LED_Indicator.
2. Place a 2-pin connector, resistor, LED and power symbols.
3. Wire the series path and label +5V_IN, LED_A, and GND as appropriate.
4. Annotate and run ERC. Fix electrical errors rather than suppressing them blindly.
5. Assign footprints from the built-in library. Check the LED anode/cathode pad mapping and resistor body dimensions.
6. Update PCB from schematic. Start with a two-layer board and a simple outline.
7. Place the input connector at the edge, keep the LED visible, and route the series path.
8. Add a ground return only if the chosen topology requires it; do not add arbitrary copper zones.
9. Run DRC against the actual fabrication house capabilities. Resolve all errors and review warnings.
10. Inspect the 3D view, export Gerbers and drill files, and inspect them in Gerber Viewer before any fabrication order.

## Files
- BOM.csv: generic learning bill of materials. MPNs and suppliers are intentionally unset.
- led_indicator.cir: simple SPICE netlist. Run only if ngspice is installed; simulation is not a substitute for hardware measurements.

## Acceptance evidence to add after completing the exercise
- KiCad version and OS.
- ERC report and reviewed exceptions.
- DRC report and reviewed exceptions.
- Screenshot/PDF of schematic and board.
- Gerber/drill file list and Gerber Viewer inspection record.
- Actual part numbers and datasheets.
