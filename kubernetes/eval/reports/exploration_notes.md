## Findings that change the plan

1. **Mainline history is PR merges.** On `main`, 77% of commits touching `content/` are
   merge commits made by the merge robot (`kubernetes-prow[bot]` / Kubernetes Prow Robot).
   One PR = one merge commit, and the diff against its first parent is the PR's net change.
   Applying the plan's `merge` and `bot` filters literally would reject almost every event.
   Proposed redefinition for Phase 5:
   - event unit = one first-parent commit on `main`, diffed against its first parent;
   - `merge` filter = drop only merges whose first-parent diff is empty inside scope;
   - `bot` filter = test the PR author parsed from `Merge pull request #N from <user>/...`,
     not the commit author. Under that rule, bot-authored PRs are 0.0% of mainline commits.
   - PR title (first body line of the merge commit) replaces the commit subject as `commit_meta.message`.
2. **About two thirds of files are generated or catalogue pages.** 1,101 of 1,729 files sit in
   generated API/config/CLI references, 490 one-file-per-feature-gate pages, 163 glossary
   entries and the metrics list. They have low cross-doc link coverage (52.8%) and change through
   mechanical regeneration commits (5 of the 30 samples). The 628 narrative files
   (concepts, tasks, tutorials, setup, hand-written reference) have 87.3% coverage.
3. **The 500-commit threshold needs an early T0.** Even before Phase 5 filters, target-group
   commits from 2022 onward are 489 (full scope) / 398 (narrative scope). The threshold is
   reached only with T0 at about 2021-01-01 (full: 591) or 2020-01-01 (narrative: 608).
4. **Phase 5 filters will remove a large share.** Reading the 30 samples, about 12–14 look like one
   coherent knowledge change (e.g. #6 in-tree storage status, #10 sidecar containers, #12 safe sysctls,
   #26 feature-gate rename, #30 effective Pod requests). About 11 are mechanical: formatting,
   typo fixes or link updates (#1, #3, #5, #11, #13, #19, #28, #29). Five are reference regeneration.
   Typo fixes spread over several files can exceed the 5-token `trivial` threshold, so a
   typo/spelling filter may be needed. This is my reading; the researcher should make the call.
5. **Link resolution needed Hugo/Netlify rules.** 99.9% resolve only after: resolving `{{< ref >}}`
   relative to the file's directory; following 515 redirect rules in `static/_redirects.base`
   (API reference pages were reorganised, e.g. `cluster-resources/lease-v1` → `coordination/lease-v1`);
   matching glossary `term_id` case-insensitively against file name and front-matter `id`.
   65 links point to HTML served from `static/docs/` (generated kubectl/API reference); these are
   counted as outside the corpus.
6. **Shortcodes Phase 3 must handle**: `include` (173) and `glossary_definition` (39) transclude other
   files; `code_sample` (376) pulls YAML from `content/en/examples/`; `{{</* ... */>}}` (92) are escaped
   examples inside the style guide, not real shortcodes. Wrapper shortcodes: `note`, `caution`,
   `warning`, `alert`, `tabs`/`tab`, `table`, `details`, `heading`.
7. **Files to exclude regardless of scope**: `content/en/docs/test.md` (smoke-test page) and
   `content/en/docs/doc-contributor-tools/` (in Hugo `ignoreFiles`). 135 generated kubeadm pages have
   no front matter.
8. History of `content/` on `main` starts 2018-05-05 (Hugo migration). This does not matter for any
   T0 proposed here.

## Proposed values (for the researcher to confirm)

| Decision | Proposal | Reason |
| --- | --- | --- |
| Scope | Narrative scope: `content/en/docs/` minus the `narrative_exclude` folders in config, minus `test.md` and `doc-contributor-tools/` | 87% link coverage (passes); changes are written by people, not regenerated. Links into excluded pages are counted in reports but produce no edges. |
| T0 | First mainline commit on or after **2021-01-01** | 487 narrative target commits (591 full scope) before filters. Close to 500 with a corpus that is less far from today's than 2020. |
| End | `1d3e64d31f` (clone HEAD, 2026-11-30) | Latest available. |
| Alternative T0 | 2020-01-01 if more events are needed after filtering (608 narrative) | Costs a longer replay and more path churn (more renames). |
| go/no-go thresholds | Keep 500 as a target, but judge on the count **after** Phase 5 filters | The pre-filter counts above overstate usable events by roughly a third to a half, based on the sample. |

Recommendation: **go**, with narrative scope and T0 = 2021-01-01, provided the researcher agrees
the ~12–14/30 coherent-change rate is good enough given that the filters and Phase 6 human review
will remove the mechanical ones.
