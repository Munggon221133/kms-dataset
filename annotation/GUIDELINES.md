# Review guidelines: batch_01 (impact of a documentation change)

## The task

Each file in `batch_01/events/` describes one real change to the Kubernetes documentation:

- the PR title;
- the **trigger**: the document that was changed, with its diff (or its full text if it is new);
- several **documents to judge**, shown as they were *before* the change.

For every document to judge, answer one question:

> **Does this document need to be changed because of the change in the trigger?**

Answer `yes`, `no` or `unsure` in your own copy of `answers_template.csv`, matching on `item_id`.
Use the `note` column for anything worth recording, especially when you answer `unsure`.

Some documents were edited in the same PR and some were not. You are not told which are which. Do not
try to guess. Judge only from the content.

## What counts as "needs to be changed"

Answer **yes** if, after the trigger change, the document as shown would be any of these:

1. **Wrong or contradictory.** It states a fact, value, flag, field, command or behaviour that the
   trigger change made untrue, or it now contradicts the trigger.
2. **Out of date or incomplete about the same knowledge.** It describes the same thing as the
   trigger, and a reader relying on it alone would miss the change in a way that matters. Example:
   the same limitation or the same procedure step also appears here.
3. **A navigation or index page that must point to the change.** It lists pages of a section and
   the trigger adds, removes or moves a page in that list.
4. **Holding content that the change moved or removed.** The trigger takes over content that this
   document contains, so keeping it here would duplicate or conflict with it.

Answer **no** if:

- the document is only related by topic, and nothing in it becomes wrong, stale or misleading;
- the only possible edit is the same kind of cosmetic fix that happens to be in the PR: typos,
  grammar, line wrapping, link formatting, figure sizing. Those are independent of the trigger's knowledge;
- the only possible edit is an optional "see also" link, and the document is not misleading without it.

Answer **unsure** only when you have read the relevant part and still cannot decide. Say why in `note`.

Tips:

- Read the trigger diff first. Then search the document for the names, flags, values or page titles
  that the diff touches. The document text is collapsed under "Show document".
- Judge the document as written, not what a perfect documentation set would contain.
- Shortcodes that pull in content at build time are shown as `[[name params]]`. Treat them as
  "content from elsewhere" and do not judge them.

## Clear examples

These come from the same corpus but are **not** part of batch_01.

**C1. yes (index page).** PR "Add Tutorial Running Kubelet in Standalone Mode". The trigger is a
new page, `tutorials/cluster-management/kubelet-standalone.md`. The document to judge is
`tutorials/_index.md`, which lists every tutorial by section. It must list the new tutorial (rule 3).

**C2. yes (same limitation elsewhere).** PR "Document snag with Secrets, stringData, and server-side
apply". The trigger `managing-secret-using-kubectl.md` adds a note that `stringData` does not work well
with server-side apply. The document to judge is `managing-secret-using-kustomize.md`, which
describes creating Secrets the same way. Its readers hit the same problem (rule 2).

**C3. yes (now incomplete about the same thing).** PR "Add Gateway API documentation". The trigger is a
new Gateway concept page. The document to judge is `services-networking/ingress.md`, which presents
Ingress without saying that Ingress is frozen and new features go into Gateway. After the change it is
misleading about where the API is heading (rule 2).

**C4. no (independent typo fixes).** PR "Fix duplicate words and minor grammar typos". The trigger
fixes a typo in `custom-resources.md`. The document to judge, `reference/node/kubelet-files.md`, had
its own unrelated typos ("for each pod pod"). Nothing in it depends on the trigger. Fixing it is
the same kind of cleanup, not a consequence of the trigger.

**C5. no (formatting only).** PR "Tweak line wrappings in 5 files of tasks/tools/". The trigger
rewraps lines in `install-kubectl-windows.md`. For `install-kubectl-linux.md` nothing becomes wrong,
even though it was rewrapped in the same PR.

## Borderline examples

These show how to decide close cases. The reasoning matters more than the label.

**B1. Same command duplicated on sibling pages, usually yes.** PR "Use cat instead of shell built-in
to read checksum". The trigger `install-kubectl-linux.md` changes `$(<kubectl.sha256)` to
`$(cat kubectl.sha256)` because the built-in does not work in every shell. `install-kubectl-macos.md`
has the same command. If the old command fails for readers, the macOS page is wrong for the same reason:
**yes** (rule 1). If you cannot tell whether the old form was actually broken, use **unsure** and say so.

**B2. Optional cross-link, usually no.** PR "document http to https redirects are allowed in http
probes". The trigger (the probes task page) explains redirect handling in detail.
`pods/pod-lifecycle.md` only says a 200–399 status means success; the PR added a link to the detailed
explanation. The lifecycle page is not wrong without the link: **no**, unless you judge that the
redirect behaviour changes what its sentence means (then **yes**, with a note).

**B3. Outdated instruction on a sibling page, yes if it is the same instruction.** PR "Fix documentation
for parallel processing work queue tasks". The trigger (fine-grained work queue) changes the install line
from `python` to `python3`, among other fixes. The coarse-grained page uses the same install
line, so it fails the same way: **yes** (rule 1). The trigger's other changes (Redis setup, completion
count) do not apply to the coarse page and would not on their own make it a **yes**.

**B4. Content moved out to a new page, yes for the page that held it.** PR "Move node shutdown section
to cluster-administration". The trigger is a new page `node-shutdown.md` with the node shutdown
material. `architecture/nodes.md` contains the same long section, so it now duplicates the new page and
should be reduced to a pointer: **yes** (rule 4). If a document only mentions node shutdown in one
sentence, that is usually **no**.

**B5. Presentation change across many pages, no.** PR "Make figure sizing more responsive". The
trigger changes how a figure is embedded in `overview/components.md`. Other pages with figures got the
same treatment, but none of their text becomes wrong: **no**. Answer **yes** only if a document refers
to the figure's content in a way the trigger changed.

## Practical steps

1. Copy `batch_01/answers_template.csv` to `batch_01/answers_<your-name>.csv`. Each reviewer works
   alone and does not discuss items until both are done.
2. Do not open `batch_01_key/`. It says which documents were really edited.
3. Fill `answer` with `yes`, `no` or `unsure` for every row. Leave nothing blank.
4. When both sheets are done, run:

   ```powershell
   uv run kmsdata annotate-import annotation/batch_01/answers_A.csv annotation/batch_01/answers_B.csv
   ```

   This computes Cohen's kappa, sets `gold_impact.quality` to `gold` or `rejected` where reviewers
   agree on every impact document, and reports how many decoys reviewers thought should also have changed.
