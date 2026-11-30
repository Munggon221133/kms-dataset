# batch_01h2: second reviewer for batch_01h

The same 30 events and 119 items as `batch_01h`, for a second person who has **not** seen the first reviewer's answers. Follow `../GUIDELINES.md`.

1. Copy `answers_template.csv` to `answers_<your id>.csv` and fill the `answer` column (yes / no / unsure).
2. Open `review.html` (or the files in `events/`) to read each event.
   Work alone. **Do not open** `../batch_01h/answers_*.csv`, `../batch_01h_key/`, `../batch_01/llm/`, `../batch_01/answers_llm_*.csv`, `../batch_01_key/` or `../../reports/`: they hold other reviewers' answers or the key.
3. Import both reviewers together: `uv run kmsdata annotate-import --batch batch_01h annotation/batch_01h/answers_H1.csv annotation/batch_01h2/answers_<your id>.csv`.
   The import reports human-human kappa; an impact document stays `yes` only when both say yes.
