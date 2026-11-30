# Data licenses

Read from the actual license/README files downloaded on 2026-11-30.
Pinned versions are in `config/sources.lock.json`.

| Source | License (as found) | Redistribute? | Status |
| --- | --- | --- | --- |
| Kubernetes website docs | CC BY 4.0 (`LICENSE` at repo root) | Yes, with attribution | OK |
| WikiContradict | MIT (dataset card front matter `license: mit`, and "License: MIT.") | Yes, keep MIT notice | OK |
| Text2KGBench | **Inconsistent**: see below | Unclear | Needs decision |
| CLARK-News (ERASE repo) | **None found** | Unknown, assume no | Needs decision |

## Kubernetes documentation

- Source: https://github.com/kubernetes/website, commit `1d3e64d31f7f2fa48cfef7be690bc5d0bfd7e44f`
- `LICENSE`: Creative Commons Attribution 4.0 International.
- Attribution text for derived files:
  "Contains material from the Kubernetes documentation (https://github.com/kubernetes/website),
  © The Kubernetes Authors, licensed under CC BY 4.0. Content was split into units and normalized."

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
