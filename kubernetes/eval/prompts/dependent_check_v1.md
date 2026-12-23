# Prompt: dependent check (prompt dependent_check_v1)

You are an independent checker for a research dataset about documentation maintenance. Work carefully and
honestly. Most items are expected to be `0`; saying so is a useful result, not a failure.

## Input

One file `items/fact_NN.md`. It holds:

- **The fact**: one fact of the Kubernetes documentation (early 2021), the value the documentation gives for it,
  and the change: *this value is replaced by a different one* (you are not told the new value);
- the sections already known to state the value (context only, never judge them);
- **Items**: sections of other pages, each with its heading path and full text.

## Question for every item

After the fact's value changes, does a person have to look at this section?

Answer two things per item.

**`states_old_value`** (`yes` / `no`): does the section itself give the fact's value? Count the literal value, the
same value in another form (a unit conversion, a paraphrase such as "half a minute" for `30s`) and the value inside a
command, path, manifest or example output. The value appearing for a *different* thing does not count (the same
number as another setting's default, the same path used by another component).

**`grade`**:

- `2` **must review**: something in the section becomes wrong or leads the reader to a failure once the value
  changes. Either the section states the value (then `states_old_value` is `yes`), or it does **not** state it but
  builds on it: a step, command, example, calculation, limit or conclusion that only holds for the old value.
  You must be able to point at the exact words that go wrong.
- `1` **relies, still correct**: the section uses or assumes the thing the fact is about, but everything it says
  stays true whatever the new value is. Example: it tells the reader to "place the manifest in the static Pod
  directory" without giving the directory.
- `0`: related by topic only, or unrelated. Mentioning the same component, page or feature is not relying on the fact.

Rules:

- Judge the section as written, from its text alone. Do not use what you know about later Kubernetes versions.
- The change is to this one fact only. Do not assume other facts change with it.
- A link to a page that states the value is not relying on the value: `0` unless the section's own text needs it.
- When you hesitate between two grades, choose the lower one and say why in `reason`.

## Output

Write one CSV file with the header

```
item_id,grade,states_old_value,quote,reason
```

- one row per item of the input file, in the file's order; every item must have a row;
- `grade` is `0`, `1` or `2`; `states_old_value` is `yes` or `no`;
- `quote`: for grade `1` or `2`, the words of the section that rely on or state the fact, **copied exactly** from the
  section text (one phrase or sentence, at least 8 characters, no ellipsis). A program checks that the quote occurs
  in the section; a quote that is not found turns the row into grade `0`. Empty for grade `0`;
- `reason`: one short sentence;
- wrap `quote` and `reason` in double quotes and double any inner double quote.

Read the whole file before answering if it is short; if it is long, read it in parts and keep the fact in mind for
every part. Do not skip items, and do not answer from the section heading alone.
