# Historical Subspace Adaptation

Aggregate companion to *Historical Subspace Adaptation: Learning After the Handoff in Agentic Genetic Screening*, AAAI 2027 Agentic Laboratories workshop edition (nine pages plus supplementary pages S1–S4).

## Quickstart

Run from the repository root with Python 3.9 or later. All calculations use the standard library and work offline.

```sh
python3 -B reproduce.py
python3 -B -m unittest -v
```

To check file integrity, run `shasum -a 256 -c SHA256SUMS` or `sha256sum -c SHA256SUMS`.

## Reading the results

In the curated test panel, the paper reports an HSA advantage over AssayLoop (AL) of **7.83 hits per 1,000 allocated slots** with a 95% interval of [1.38, 15.07]. At a common recorded count the estimate is **3.89** with an interval of [−0.87, 8.90]. The latter interval includes zero. The two comparisons answer different questions.

Across the wider panel, Tables S5 and S7 each sum to **8,393 versus 8,120**. The difference of **273** divided by 53 screens gives **5.15** extra hits per 1,000 allocated slots. The two tables partition the same observations. Adding the tables together would double the sample size. The total also masks losses. Table S7 reports 27 wins, six ties and 20 losses. The paper reports pooled recall rising from 17.20% to 17.78%, while the equally publication-weighted change was −0.63 percentage points [−4.07, 2.47] (page 7). These last summaries are quoted for context.

## Evidence and scope

| File | Source | What the program checks |
| --- | --- | --- |
| `panels.csv` | Page 5, Table 1, all three rows | Subtracts printed AL means from HSA means and checks reported estimates against the printed intervals. |
| `totals.csv` | Supplement page S3, Tables S5 and S7, rows numbered from one in printed order, excluding totals | Sums screen counts and both hit columns separately in each table and requires agreement. |
| `test_reproduce.py` | Table 1, both appendix total rows and page 7 | Checks the published values, rounding, and rejection of inconsistent or duplicated rows. |

The CSV files contain only selected printed summary columns. In Table 1, `reported` is the paper's allocated-budget difference and `common` is its common-count difference. The adjacent bounds are the reported pointwise 95% publication-bootstrap intervals. The external row repeats the allocated values where the paper says “Same as round ten.” The external printed means give 209.42 − 206.14 = 3.28. The paper reports 3.27, a difference consistent with rounding. The unrounded values are unavailable here.

This snapshot reproduces arithmetic on printed aggregates. The reported intervals, paired outcomes and publication-weighted estimates cannot be reconstructed from these columns alone. The snapshot excludes the underlying records, original study software, audit archive, models and paper files. Agreement between the tables provides an arithmetic check only.

## Edition fingerprints

SHA-256 identifiers for matching the source edition independently.

- Combined paper and supplement, 13 pages — `438e59329234c5d67bea6d25519d5988c8eabb58c314321fced5e1a9cbe00e30`
- Standalone supplement, 4 pages — `e0a59cb59574af4a22bf45186be8a100919ffef017fcbf440474b66f766ef1c1`
