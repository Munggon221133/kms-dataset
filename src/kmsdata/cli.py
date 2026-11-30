"""Command-line entry point: one command per phase, plus build-all."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import typer

from .config import load_config

app = typer.Typer(no_args_is_help=True, add_completion=False)


@app.command()
def acquire(only: Optional[list[str]] = typer.Option(None, help="k8s|erase|wikicontradict|text2kgbench")):
    """Phase 1: download raw data and pin versions."""
    from . import acquire as mod

    res = mod.run(load_config(), only)
    typer.echo(json.dumps(res, indent=2))
    if res["errors"]:
        raise typer.Exit(1)


@app.command()
def explore():
    """Phase 2: survey the Kubernetes corpus and write reports/exploration.md."""
    from . import explore as mod

    typer.echo(mod.run(load_config()))


@app.command()
def parse():
    """Phase 3: parse the corpus at T0 into documents.jsonl and units.jsonl."""
    from . import parse as mod

    typer.echo(json.dumps(mod.run(load_config()), indent=2))


@app.command()
def graph():
    """Phase 4: build edges.jsonl and the hidden-link sets from the Phase 3 output."""
    from . import graph_run as mod

    res = mod.run(load_config())
    typer.echo(json.dumps(res, indent=2))
    if any(res["check_failures"].values()):
        raise typer.Exit(1)


@app.command()
def events():
    """Phase 5: extract change events from Git between T0 and end."""
    from . import events as mod

    res = mod.run(load_config())
    typer.echo(json.dumps(res, indent=2))
    if any(res["check_failures"].values()):
        raise typer.Exit(1)


def _existing_files(paths: list[Path]) -> list[Path]:
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        raise typer.BadParameter("answer file not found: " + ", ".join(missing))
    return paths


@app.command("annotate-build")
def annotate_build(batch: str = "batch_01",
                   force: bool = typer.Option(False, "--force", help="overwrite an existing batch (deletes it)"),
                   n: Optional[int] = typer.Option(None, help="events to sample (default annotation.n_events)"),
                   exclude: Optional[list[str]] = typer.Option(None, help="never sample events already in this batch "
                                                                          "(repeatable)")):
    """Phase 6: sample events, add decoys, write blind review files to annotation/<batch>/."""
    from . import annotation as mod

    try:
        typer.echo(json.dumps(mod.build_batch(load_config(), batch, force=force, n_events=n,
                                              exclude_batches=exclude), indent=2))
    except (FileExistsError, FileNotFoundError) as e:
        raise typer.BadParameter(str(e))


@app.command("annotate-second-reviewer")
def annotate_second_reviewer(src: str = "batch_01h", dst: str = "batch_01h2",
                             force: bool = typer.Option(False, "--force", help="overwrite an existing batch")):
    """Copy a human batch (same items, blank sheet) for an independent second reviewer."""
    from . import annotation as mod

    try:
        typer.echo(json.dumps(mod.build_second_reviewer(load_config(), src, dst, force=force), indent=2))
    except (FileExistsError, FileNotFoundError) as e:
        raise typer.BadParameter(str(e))


@app.command("annotate-import")
def annotate_import(answers: list[Path], batch: str = "batch_01",
                    kind: str = typer.Option("human", help="human | llm (llm labels never set quality=gold)")):
    """Phase 6: import filled answer sheets (one CSV per annotator), compute kappa, update events."""
    from . import annotation as mod

    if kind not in ("human", "llm"):
        raise typer.BadParameter("kind must be human or llm")
    typer.echo(json.dumps(mod.import_batch(load_config(), batch, _existing_files(answers), kind), indent=2))


@app.command("annotate-human-check")
def annotate_human_check(src: str = "batch_01", dst: str = "batch_01h", per_stratum: int = 10,
                         force: bool = typer.Option(False, "--force", help="overwrite an existing batch")):
    """Copy a stratified subset of LLM-reviewed events into a blind batch for people to check."""
    from . import annotation as mod

    try:
        typer.echo(json.dumps(mod.build_human_check(load_config(), src, dst, per_stratum, force=force), indent=2))
    except FileExistsError as e:
        raise typer.BadParameter(str(e))


@app.command("annotate-compare")
def annotate_compare(human_batch: str = "batch_01h", llm_batch: str = "batch_01"):
    """Agreement between imported human answers and the LLM adjudication."""
    from . import annotation as mod

    typer.echo(json.dumps(mod.compare_human_llm(load_config(), human_batch, llm_batch), indent=2))


@app.command()
def facts():
    """Phase 7.1: target-fact candidates from the T0 corpus (no LLM)."""
    from . import facts as mod

    typer.echo(json.dumps(mod.run(load_config()), indent=2))


@app.command("review-page")
def review_page(batch: str):
    """Build annotation/<batch>/review.html, an offline page for human reviewers."""
    from . import review_html

    typer.echo(str(review_html.build(load_config(), batch)))


@app.command("import-batch02")
def import_batch02(answers: list[Path],
                   batch: str = typer.Option("batch_02", help="batch_02 (standard) | batch_04 (cross-type)")):
    """Plan 7.5: import reviewer sheets for the synthetic-label check (annotation/batch_02 or batch_04)."""
    from . import synth

    typer.echo(json.dumps(synth.import_batch02(load_config(), _existing_files(answers), batch), indent=2))


@app.command("rq2-score")
def rq2_score(pred: Path = typer.Argument(..., help="JSONL: {event_id, flagged_documents: [...]} per event"),
              split: str = typer.Option("test", help="dev | test"),
              n_boot: int = typer.Option(10000, help="bootstrap resamples"),
              out: Optional[Path] = typer.Option(None, help="also write the full result (with per-event rows) as JSON")):
    """Score RQ2 predictions by label source (reviewed / human / llm_only / silver) with 95% bootstrap CIs."""
    from . import evalstats

    if split not in ("dev", "test"):
        raise typer.BadParameter("split must be dev or test")
    _existing_files([pred])
    res = evalstats.score_rq2(load_config(), pred, split, n_boot)
    if out:
        out.write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    typer.echo(evalstats.format_rq2(res))


@app.command("synth-human-check")
def synth_human_check(variant: str = typer.Option("cross_type", help="standard (batch_02) | cross_type (batch_04)"),
                      frac: float = typer.Option(0.15, help="share of kept events to sample"),
                      force: bool = typer.Option(False, "--force", help="overwrite the batch (deletes answers)")):
    """Plan 7.5: sample kept synthetic events for a human label check, equally across labels."""
    from . import synth

    if variant not in synth.HUMAN_CHECK_BATCH:
        raise typer.BadParameter("variant must be standard or cross_type")
    try:
        typer.echo(json.dumps(synth.build_human_check_75(load_config(), frac, force=force, variant=variant), indent=2))
    except (FileExistsError, ValueError) as e:
        raise typer.BadParameter(str(e))


@app.command("crosstype-export")
def crosstype_export(force: bool = typer.Option(False, "--force", help="overwrite stored 7.3x outputs (deletes them)")):
    """v0.2: work folders for cross-type synthetic triggers (conflicting edits, superseding new pages)."""
    from . import synth

    try:
        typer.echo(json.dumps(synth.export_crosstype(load_config(), force=force), indent=2))
    except FileExistsError as e:
        raise typer.BadParameter(str(e))


@app.command("crosstype-redo")
def crosstype_redo(force: bool = typer.Option(False, "--force", help="overwrite an existing archive of this round")):
    """v0.2: archive the current 7.3x round, keep outputs that pass the checks, reissue briefs for the rest."""
    from . import synth

    try:
        typer.echo(json.dumps(synth.crosstype_redo(load_config(), force=force), indent=2))
    except (FileExistsError, ValueError) as e:
        raise typer.BadParameter(str(e))


@app.command("crosstype-status")
def crosstype_status():
    """v0.2: which cross-type work folders are complete and usable."""
    from . import synth

    typer.echo(json.dumps(synth.crosstype_status(load_config()), indent=2))


@app.command("check-export")
def check_export(variant: str = typer.Option("cross_type", help="standard | cross_type"),
                 force: bool = typer.Option(False, "--force", help="overwrite stored items, key and answers")):
    """7.4 blind check: write label-hidden items for an independent checker (7.4x for cross-type)."""
    from . import synth

    if variant not in ("standard", "cross_type"):
        raise typer.BadParameter("variant must be standard or cross_type")
    try:
        typer.echo(json.dumps(synth.export_check(load_config(), force=force, variant=variant), indent=2))
    except FileExistsError as e:
        raise typer.BadParameter(str(e))


@app.command()
def mislabel():
    """Phase 8: nested, stratified declared_type flips at the configured rates (RQ6)."""
    from . import mislabel as mod

    typer.echo(json.dumps(mod.run(load_config()), indent=2))


@app.command()
def external():
    """Phase 9: convert WikiContradict, CLARK and Text2KGBench to JSONL."""
    from . import external as mod

    typer.echo(json.dumps(mod.run(load_config()), indent=2))


@app.command()
def splits():
    """Phase 10: dev/test splits (splits.json) and the RQ4 replay sequence and checkpoints."""
    from . import splits as mod

    typer.echo(json.dumps(mod.run(load_config()), indent=2))


@app.command()
def materialize(sha: str = typer.Option(..., help="commit SHA"),
                out: Optional[Path] = typer.Option(None, help="output folder (default data/interim/materialized/<sha>)")):
    """Phase 10: documents/units/edges of the corpus at any SHA, with the Phase 3-4 code."""
    from . import splits as mod

    cfg = load_config()
    out = out or cfg.path("interim") / "materialized" / sha[:12]
    typer.echo(json.dumps(mod.materialize(cfg, sha, out), indent=2))


@app.command("export-experiment")
def export_experiment():
    """Write experiment_set/: the T0 knowledge base as .md files and every incoming document with its expected result."""
    from . import experiment_set as mod

    typer.echo(json.dumps(mod.export(load_config()), indent=2))


@app.command()
def validate():
    """Check every output file against its schema."""
    from .schemas import schema_for, validate_jsonl

    cfg = load_config()
    errors: list[str] = []
    n = 0
    root = cfg.path("processed")
    for p in sorted(root.rglob("*.jsonl")):
        model = schema_for(p, root)
        if model:
            n += 1
            errors += validate_jsonl(p, model)
    for e in errors[:50]:
        typer.echo(e)
    typer.echo(f"schema: checked {n} files, {len(errors)} errors")
    from .consistency import check_all

    rules = check_all(cfg)
    for rule, items in rules.items():
        typer.echo(f"FAIL {rule}: {len(items)} (e.g. {items[:3]})")
    typer.echo(f"cross-file rules: {len(rules)} failing")
    if errors or rules:
        raise typer.Exit(1)


@app.command("build-all")
def build_all():
    """Run every phase that needs neither a person nor an LLM, from data/raw and stored answers."""
    from . import build

    typer.echo(json.dumps(build.build_all(load_config()), indent=2))


if __name__ == "__main__":
    app()
