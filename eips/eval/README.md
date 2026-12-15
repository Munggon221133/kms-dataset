# eips/eval

Evaluation data for `eips/`. Never read when the graph is built.

## requires_edges.jsonl

Document-level dependency edges written by the EIP authors: one line per entry of the `requires` field in a
proposal's front matter, taken from the 626 files in `eips/docs/` without change. EIP-1 defines the field: a
dependency exists only when the proposal cannot be understood or implemented without a concept or technical
element from the other one; mentioning another EIP is not a dependency.

| Field | Meaning |
| --- | --- |
| `source` | document id of the proposal that has the `requires` field |
| `target` | document id of the required proposal, or `null` when it is not in `eips/docs/` |
| `source_eip`, `target_eip` | the two EIP numbers |
| `target_status` | `in_dataset`, `moved_to_ercs` (the target is an ERC, now in ethereum/ercs) or `not_in_source` (no such file at the source) |
| `linked_in_body` | `true` when the body of `source` has a markdown link to `eip-<target_eip>` |

| | Edges | `linked_in_body` true | false |
| --- | --- | --- | --- |
| `in_dataset` | 931 | 786 | 145 |
| `moved_to_ercs` | 10 | 7 | 3 |
| `not_in_source` | 2 | 2 | 0 |
| all | 943 | 795 | 148 |

345 of the 626 proposals have a `requires` field.

## Limits

- The labels are at document level. The graph's main node is the section, so predicted section-level `DEPENDS`
  edges must be reduced to document pairs before they are compared.
- An absent `requires` edge is not proof of no dependency: authors may have left one out.
- 786 of the 931 usable edges are also plain links in the body, which a `REFERENCES` edge finds without a model.
  Report the 145 edges with no link separately.
- The front matter also holds `title`, `status`, `type` and `category`. Keep `requires` away from any model input.
- No change events were built. Since 2021 only 154 commits changed two or more EIP files, so co-edited files give
  few events.
