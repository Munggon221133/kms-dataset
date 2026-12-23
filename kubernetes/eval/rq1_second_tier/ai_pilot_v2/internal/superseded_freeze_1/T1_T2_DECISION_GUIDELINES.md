# T1 or T2: decision guideline V2

The examples are invented (a server whose default port changes from 8080 to 9090, a field renamed from `diskSize` to `volumeSize`),
so they give nothing away about the pilot units.

## Order of decisions

1. **Impact.** Accept the new value; keep every unrelated fact. Does any part of the unit become false, does an example or
   command stop working or give another result, or does a step stop reaching its goal? You must be able to say why in one sentence
   that starts from the fact (one inference step).
   - No, but it could now mislead a reader: `should_review`.
   - No: `not_affected`. This includes historical statements that stay true.
   - Not decidable from what is shown: `cannot_judge`.
2. **Tier**, only for `must_update`. Ask: *does the unit itself assert, define, declare or directly describe the changed fact?*
   - Yes: **T1**.
   - No, it uses or relies on the fact: **T2**, with a dependency kind.
3. **Both roles in one unit:** choose **T1** and set `mixed_roles: true`. A unit that asserts the fact must be corrected whatever its examples
   say, so T1 always wins. The flag keeps the case visible; every flagged unit goes to adjudication.

**The old value being present never decides the tier.** It is neither required for T1 (a paraphrase counts) nor enough for it.

## Roles

| Unit | Decision |
|---|---|
| "The server listens on port 8080 by default." | T1 |
| "An unconfigured server is reachable on 8080/tcp." | T1, paraphrase |
| Field table row: "`diskSize`: size of the disk" | T1, definition |
| "`diskSize` controls how large the disk is." | T1, field description |
| YAML with `diskSize: 10Gi` | T2, example_instance |
| `curl localhost:8080/health` for a server on defaults | T2, procedure_step |
| Sample output that shows the old field or value | T2, example_instance |
| "Run the tool with `--port 8080` to reach the default server." | T2, procedure_step |
| "Two servers on one host collide, so change one port." | not_affected, true for any default |
| "Open ports 8080 to 8083 for four default servers." | T2, quantitative |
| Paragraph: "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" | T1, `mixed_roles: true` |
| Release note: "In 1.2 the default port was changed to 8080." | not_affected, history |
| Another product that also uses port 8080 | not_affected, different fact |

Sentences that *tell the reader to use* a renamed flag or field in a step are T2. Sentences that *say what the flag or field is or does* are T1.

## T2_explicit and T2_implicit

These describe the text, not the tier. Annotators do not enter them. After labelling, code marks each T2 unit:

- `T2_explicit`: the unit contains the old value or identifier, or a listed alias.
- `T2_implicit`: it does not.

`internal/lexicon.json` holds the patterns, fixed before any V2 label:

- Text is the unit's rendered and raw text without backticks and asterisks.
- Identifiers match as whole tokens and case-sensitively: `Waiting` is not "waiting", `system:unauthenticated` is not a prefix of a longer name.
- Aliases are listed per fact: spelling and case variants, unit forms (`30s` for 30 seconds), and close wordings of a value that is a phrase.
- **Generic values** ("Waiting", "30 seconds", "1.18", "v1.15") also occur with other meanings. Their T2_explicit units carry `generic: true`, and a
  person confirms during adjudication that the match is the fact's own value.

`T2_explicit` does **not** mean that BM25 or another method retrieves the unit within its top k. That is measured separately, from real ranks.
