# Data licenses

Read from the actual license/README files downloaded on 2026-11-30.
Pinned versions are in `sources.lock.json`.

| Source | License (as found) | Redistribute? | Status |
| --- | --- | --- | --- |
| Kubernetes website docs | CC BY 4.0 (`LICENSE` at repo root) | Yes, with attribution | OK |
| Ethereum EIPs | CC0 1.0 (`LICENSE.md` at repo root, read on 2026-12-15) | Yes, no conditions | OK |
| WikiContradict | MIT (dataset card front matter `license: mit`, and "License: MIT.") | Yes, keep MIT notice | OK |
| Text2KGBench | **Inconsistent**: see below | Unclear | Needs decision |
| CLARK-News (ERASE repo) | **None found** | Unknown, assume no | Needs decision |

## Kubernetes documentation

- Source: https://github.com/kubernetes/website, commit `1d3e64d31f7f2fa48cfef7be690bc5d0bfd7e44f`
- `LICENSE`: Creative Commons Attribution 4.0 International.
- Attribution text for derived files:
  "Contains material from the Kubernetes documentation (https://github.com/kubernetes/website),
  © The Kubernetes Authors, licensed under CC BY 4.0. Content was split into units and normalized."

## Ethereum Improvement Proposals (EIPs)

- Source: https://github.com/ethereum/EIPs, commit `4dd743554f61b153d43112104d1d2df3217e9083` (2026-12-15), folder `EIPS/`
- `LICENSE.md`: CC0 1.0 Universal. EIP-1 requires every proposal to carry the line "Copyright and related rights
  waived via CC0".
- CC0 asks for no attribution. Credit is given anyway: "Contains Ethereum Improvement Proposals
  (https://github.com/ethereum/EIPs), by the EIP authors, released under CC0 1.0."
- `eips/docs/` holds 626 files unchanged. The 365 `status: Moved` stubs (ERCs, now in ethereum/ercs) and `assets/`
  were not copied.

## WikiContradict

- Source: Hugging Face `ibm-research/Wikipedia_contradict_benchmark`, revision `c20e361f985ed480a659b35d98b49f2311fcd174`
- License: MIT. Passages originate from Wikipedia (CC BY-SA), so attribution to Wikipedia should also be kept.

## Text2KGBench — needs a decision

- Source: Zenodo record 7916716 (DOI 10.5281/zenodo.7916716)
- Zenodo metadata: `cc-by-4.0`.
- `data/LICENSE` header says "licensed under a Creative Commons Attribution-ShareAlike 4.0
  International License", but the legal code appended below it is CC BY 4.0.
- Zenodo description says "Creative Commons Attribution-ShareAlike 4.0 International (CC BY 4.0)".
- The three statements disagree (BY vs BY-SA). No NonCommercial term was found in the archive's
  text files. The plan's note that part of the upstream data is non-commercial (DBpedia-WebNLG)
  was not confirmed or ruled out from these files.
- Safe reading: treat as CC BY-SA 4.0 (the stricter one). Derived files would then have to be
  released under BY-SA.

## CLARK-News (ERASE repository) — needs a decision

- Source: https://github.com/belindal/ERASE, commit `b93f898780b3cf40fedd4e9a00c51af9a27688bc`
- No LICENSE/COPYING file in the repo; README does not mention a license; the GitHub API reports
  no license.
- Without a license, the default is all rights reserved: the data cannot be redistributed.
- `CLARK_news/` also contains `external_sources.json` (6 MB), which appears to hold text gathered
  from third-party web sources whose own copyright would apply.
- Per plan Phase 1, no substitute source was sought.

## What is committed (decided in Phase 9, 2026-11-30)

| Converted file | Committed? | Why |
| --- | --- | --- |
| `wikicontradict/eval/pairs.jsonl` | yes | MIT. Passages are Wikipedia text (CC BY-SA 4.0), so credit Wikipedia and keep the article URL (`url` field). |
| `text2kgbench/eval/sample.jsonl` | yes | Redistributable under either reading of its licence (CC BY 4.0 or CC BY-SA 4.0). It is treated as **CC BY-SA 4.0**, the stricter one. The DBpedia-WebNLG part comes from the WebNLG corpus, which is reported to carry a non-commercial clause; that was not verified from the downloaded files, so treat that part as non-commercial use only. |
| `data/processed/clark/*` | **no** (`.gitignore`) | No licence was found, so the data is all rights reserved and partly third-party news text. Only the converter is kept, on branch `legacy/kmsdata` (`src/kmsdata/external.py`): run `kmsdata acquire` then `kmsdata external` there to rebuild locally. |

Attribution texts to include with the released dataset:
- WikiContradict: "WikiContradict benchmark (IBM Research), MIT License; passages from Wikipedia, CC BY-SA 4.0."
- Text2KGBench: "Text2KGBench by Nandana Mihindukulasooriya, Sanju Tiwari, Carlos F. Enguix and Kusum Lata,
  DOI 10.5281/zenodo.7916716, licensed under CC BY-SA 4.0 (see data/LICENSE in the archive)."
