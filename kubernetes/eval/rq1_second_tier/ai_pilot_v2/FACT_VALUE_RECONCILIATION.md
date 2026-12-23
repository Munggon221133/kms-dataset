# Reconciliation of the new values

## Result

The six "inconsistent" facts are **resolved without a guess**. Each has two new values **on purpose**: one for the conflicting event and
one for the superseding events. Every incoming document states exactly the value in its own `expected.json`. The error is in the
export: `facts.jsonl` has room for one value and holds the conflicting one, while the annotation tools show the superseding edit.

No case needs a decision. Nothing in the original dataset was changed.

## Evidence

1. **Design.** `prompts/trigger_generate_v1.md` asks for a superseding value and, separately, a conflicting value in `meta.json`.
   `trigger_generate_crosstype_v2.md` lists both and says: "Do not swap them: the new page uses the superseding value, even when it differs
   from the conflicting value."
2. **Documents.** All 37 DEV pilot events were read. Each non-additive document contains its own value and none contains the other event's value.
3. **Export error.** `tools/select_facts.py` takes the first event that is not additive, in id order. That is the conflicting event whenever one exists.
4. **Display error.** `tools/build_annotation_tool.py` shows the edit of the existing page, which is always the superseding event.

## The six facts

| Fact | Old value | `facts.jsonl` / conflicting event | Superseding events (edit and new page) | V1 judgments affected |
|---|---|---|---|---|
| `0aecc59d…` | first configured `service-cluster-ip-range` | secondary configured … | last configured … | 71 |
| `0fb785d2…` | `certificate-authority-data` | `ca-bundle-data` | `certificate-authority-bundle` | 105 |
| `59b9f156…` | `--runtime-config` | `--enable-api-groups` | `--api-enablement` | 83 |
| `86a681c8…` | 30 seconds | 90 seconds | 60 seconds | 83 |
| `b15560f8…` | `$GOPATH/src/github.com/kubernetes-sigs/reference-docs` | `$HOME/src/reference-docs` | `$GOPATH/src/k8s.io/reference-docs` | 83 |
| `c6dd24ec…` | `fsGroup` | `ownerGroup` | `volumeGroup` | 96 |

For all six: the values are intentional, the metadata is an export error, and the verified document value is used. The superseding edit
was written by a Claude model, the superseding new page by an OpenAI model; both state the same value.

The other four are consistent: `4933916b…` and `fccfb336…` have one value in all events; `a13307b7…` and `bac3e92b…` have no conflicting event.

## Decision

- Each value becomes its own scenario: `<fact>-s1` for the superseding events (10, primary), `<fact>-s2` for a different conflicting value (6, secondary).
- Each scenario shows only the text of its own event. `bac3e92b…` had no edited page, so V1 showed no incoming text; V2 shows the statement from its new page.
- Judgments are never copied between scenarios. The mapping is in `internal/v1_v2_map.jsonl`, the events per scenario in `internal/facts.jsonl`.

## Smaller points

- **Trailing period.** The old and new paths of `b15560f8…` end in "." because the page puts the sentence period inside the code
  mark. The period is not part of a path, so V2 shows the value without it. The documents are shown as they are.
- **Candidate pool.** V1's BM25 query contained the conflicting value. Repeating it with the superseding value gives the same top 15 for
  all six facts, so the pool was not biased. The dense query could not be repeated here (no model or vectors).
- **Main set.** `select_facts.py` builds the 60 TEST facts with the same code, so they probably have the same error. They were not opened.
