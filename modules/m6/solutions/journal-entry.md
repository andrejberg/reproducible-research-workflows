## 2026-12-01

- M6: combined the 36 growth curves of the four glucose workbooks into one table and
  merged it with the conditions. Only three conditions reach an optical density above
  0.7; more glucose does not mean more growth in this data.
- Stored the curves as a labelled array in `ecoli-growth-glucose.nc`, with source,
  creators, licence and units as attributes.
- Recorded what the source does not say as attributes with "not stated in the source":
  strain, medium, instrument, wavelength, blank correction, and the meaning of the sheet
  suffixes.
- Next step: ask the creators about the gaps, and whether sheet `35_0.1%n` was read at
  35 or 37 °C (the reader logged 37 °C).
