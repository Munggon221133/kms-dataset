# How to run the batches in ChatGPT

`batches/` holds 47 files, `batch_001.md` to `batch_047.md`. Each file is complete on its own: rules, scenario, evidence, units and answer format.
**Upload one batch file per new chat. Nothing else needs uploading.** `01_ANNOTATION_GUIDELINES.md` and `output_schema.json` repeat what is in
every batch, for your reference.

**Settings.** Use one GPT model for all 47 batches (planned: GPT-5.5 Thinking). Use a temporary chat, or turn off memory, custom instructions,
web search and connected apps. Do not work inside a project that has other files.

**For each batch**

1. Open a **new** chat and attach the batch file.
2. Paste this message:

```
The attached file is the complete task. Follow its instructions exactly and use nothing but the file. Do not browse the web.
Judge every unit yourself by reading it; do not label units with code.
Return the JSON Lines the file asks for in one code block, one line per unit, in order, and nothing else.
```

3. Copy the reply into a text file with the batch's name, `batch_001.jsonl`, in the answer folder. Keep the reply as it is; surrounding text or
   code marks do no harm.
4. If units are missing, write only `Continue with the missing units.` in the same chat and add the lines to the same file. If a line is malformed,
   write only `Repeat unit N in the required format.` Never ask the model to reconsider a label.

Write down the exact model name shown in the chat and the date. If the model changes, start all batches again with one model.
Do not tell the model anything about the study, other annotators or the answers you expect.
