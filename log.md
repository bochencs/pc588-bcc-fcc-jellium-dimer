# Reproduction record · PC-000588

2026-12-13 · Python 3.13.13 · mpmath 1.3.0.

The generator bracketed the FCC attraction with rational bounds. At 813426975738 ticks the 32-term derivative **upper** bound minus the FCC attraction is approximately −4.9078267e−16. At the next tick the derivative **partial sum** minus the attraction is approximately +4.6436881e−15. The official checker also rejected that next tick with 32 terms and 12 shells.

Holding `correlation_ticks = 813426975738` and `kinetic_terms = 32` fixed, each permitted `ewald_shells` value was passed to a fresh process running the unmodified checker on a temporary submission directory.

| Shells | Official outcome |
|---:|---:|
| 3 | no positive separation certified |
| 4 | 7.901349788573959e-05 |
| 5 | 7.91682112044615e-05 |
| 6 | 7.91682516246379e-05 |
| 7 | 7.916825162699418e-05 |
| 8–12 | 7.916825162699421e-05 for each |

The submitted 12-shell certificate returned L3, approximately 42.2853% above the frozen 0.000055640486665 comparator. `check_output.txt` contains unedited stdout for this run, not a score inferred from the independent calculation.

The independent 115-digit interval run used 512 combined Ewald terms for small arguments and 256 kinetic terms per lattice. Enclosing the two optimized corrections separately gave a minimum scaled separation strictly between `0.00008016193022686887367696985938439496473061` and `0.00008016193022686887367696985938439496473062`.

SHA-256 of the official `tests/verifier/check.py`: `71f5d6892483f03267d19e2a5da118a428f0b3b86beb9ec1d5f13547424fdfa3`.

SHA-256 of `submission/certificate.json`: `8f789b19d1b4560ab460e434865486e7aed3ef18d5cbe3e5ee5134b8c8d4b3cf`.
