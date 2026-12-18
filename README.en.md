# Orientation Lab — Academic visual demonstration

The standalone web demo in this branch is an educational scene player
that presents a series of illustrative orientation views.

## Run
1. Clone the repository or download `simulasyon/web/index.html`.
2. Open it in a JavaScript-enabled browser. No server, package
   installation, or internet connection is required.
3. Play, pause, navigate, reset, or select a scene. Direct selection
   cancels automatic playback.
4. The left/right arrows and space bar operate the presentation.
   Touch-friendly buttons are also provided.

## Verification
- State management: 14/14 automated logic checks (also run within the page).
- Embedded JavaScript and handlers: 10/10 mocked DOM checks.
- Actual-browser visual inspection and physical-system validation are
  not included in these results.

All views are synthetic, schematic, and not to scale. This module has
no flight dynamics, real telemetry, flight commands, target detection or
tracking, motor outputs, or hardware integration. Its checks are not
evidence of physical flight performance.

See [design and verification notes](belgeler/web_simulasyon.md) and
[flow diagram](belgeler/akis_diyagrami.md). The existing [README](README.md)
for unrelated academic data work remains unchanged.

## STL model viewer

A local viewer for six supplied STL parts is available in
`simulasyon/model-inceleme`. The [Turkish setup guide](belgeler/model-inceleme/README.md)
includes screenshots, display settings and the Word report.
