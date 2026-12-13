# Altair LTE benchmark dataset

This directory contains a small, processed, anonymized LTE comparison dataset imported from the public [Altair project](https://github.com/jbejart/Altair), release v1.1.1.

## Included files

- `Altair_measurements_aligned.csv`: smartphone measurements grouped by anonymized device and time interval.
- `nemo_measurements_aligned.csv`: aligned reference measurements from the Anite NEMO Invex system.

The source project documents the dataset as aggregated and aligned, not raw instrument exports. Direct identifiers in the included sample are anonymized. Coordinates are retained because they are part of the published benchmark; downstream users should treat them as location data.

## License and attribution

The Altair project and its data are published under the MIT License. The original license text is reproduced in [LICENSE.txt](LICENSE.txt). Preserve this attribution when redistributing these files:

- Jairo Jorge Bejar Torreblanca
- Alexandra Judith Benavente Vera
- Alberth Ronal Tamo Calla

Source repository: https://github.com/jbejart/Altair
Source data documentation: https://github.com/jbejart/Altair/tree/main/data
Source version described by upstream README: v1.1.1

## Limitations

- This is an external LTE reference dataset, not a measurement from OpenSmartphone-YE, CM5, a Yemen operator, or a modem selected for this project.
- It supports pipeline validation and comparative-method development only.
- It must not be used to infer Yemen coverage, operator compatibility, device certification, or acceptance of the OpenSmartphone-YE RF subsystem.
- Aggregated means and standard deviations limit what can be inferred; raw time-series and calibrated reference instrument traces are not included here.
- No dataset rows are labeled as CM5 or as physical evidence for this project.
