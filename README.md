# PC-000588 · Correlated dimer separation in periodic jellium

For `100 ≤ r_s ≤ 150` the official lower bound on the scaled optimized FCC-minus-BCC energy is **0.00007916825162699421**. The independent calculation in `verify_gap.py` raises the uniform lower bound to **0.00008016193022686887367696985938439496473061** by allowing the two minimizing correlations to differ.

Only `submission/certificate.json` goes to the official checker. Set `TASK` to the official PC-000588 task root and run from this directory with Python 3.10 or newer. Generation uses the standard library; the official and supplemental checks require mpmath (tested with 1.3.0).

```sh
python3 -O generate_certificate.py
python3 -B "$TASK/tests/verifier/check.py" submission | cmp - check_output.txt
python3 -O verify_gap.py
```

The generator proves the last certifiable correlation tick with rational inequalities. The supplemental script uses an independent combined Ewald kernel and a strong-convexity error bound. Neither depends on removable Python assertions. See [Proof.md](Proof.md) and [log.md](log.md) for the argument and the checker sweep.

**Scope:** this compares two specified zero-temperature variational families. It is distinct from the universal jellium lower-bound question PC-4731. It gives neither a lower bound on arbitrary fermionic states nor a proof of crystallization.
