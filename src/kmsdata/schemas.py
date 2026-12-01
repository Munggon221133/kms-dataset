"""Pydantic models for every output file (plan section 2.2).

Field names are part of the spec. Extra fields are allowed (the plan permits
adding fields) but renaming/removing existing ones must be reported.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class _Record(BaseModel):
    model_config = ConfigDict(extra="allow")


UnitType = Literal["document", "section", "paragraph", "list", "code_block", "table"]
EdgeType = Literal["CONTAINS", "REFERENCES"]
DeclaredType = Literal["existing_knowledge_update", "new_knowledge"]
ChangeLabel = Literal["additive", "superseding", "conflicting"]


class Document(_Record):
    doc_id: str
    snapshot_sha: str
    title: str
    front_matter: dict[str, Any]
    content_hash: str
    n_units: int = Field(ge=0)
    n_tokens: int = Field(ge=0)


class Unit(_Record):
    unit_id: str
    doc_id: str
    unit_type: UnitType
    heading_path: list[str]
    order: int = Field(ge=0)
    text: str = Field(min_length=1)
    raw_text: str
    content_hash: str
    n_tokens: int = Field(ge=0)


class Edge(_Record):
    edge_id: str
    source: str
    target: str
    edge_type: EdgeType
    cross_document: bool
    evidence: dict[str, Any] = Field(default_factory=dict)


class Trigger(_Record):
    doc_id: str
    new_content: str
    changed_unit_ids: list[str]


class GoldImpact(_Record):
    doc_ids: list[str]
    unit_ids: list[str]
    quality: Literal["silver", "gold", "rejected"]


class Event(_Record):
    event_id: str
    source: Literal["git", "synthetic"]
    commit_sha: str | None
    parent_sha: str
    timestamp: str
    declared_type: DeclaredType
    trigger: Trigger
    gold_impact: GoldImpact
    commit_meta: dict[str, Any] = Field(default_factory=dict)
    filters_passed: list[str] = Field(default_factory=list)


class TargetFact(_Record):
    description: str
    old_value: str
    new_value: str


class Generator(_Record):
    model: str
    prompt_version: str
    seed: int


class SyntheticEvent(Event):
    change_label: ChangeLabel
    target_fact: TargetFact
    generator: Generator
    human_verified: bool = False
    contested: bool = False  # label disputed by human review; kept for analysis, not in the main set


class LinkMask(_Record):
    mask_id: str
    edge_id: str
    source_unit_id: str
    target: str
    masked_text: str
    split: Literal["dev", "test"]


class MislabelVariant(_Record):
    event_id: str
    declared_type_noisy: DeclaredType
    flipped: bool


SCHEMA_BY_FILE: dict[str, type[BaseModel]] = {
    "documents.jsonl": Document,
    "units.jsonl": Unit,
    "edges.jsonl": Edge,
    "link_masks.jsonl": LinkMask,
    "events.jsonl": Event,
    "events_rotated.jsonl": Event,
    "events_single.jsonl": Event,
    "synthetic_events.jsonl": SyntheticEvent,
    "rate_10.jsonl": MislabelVariant,
    "rate_25.jsonl": MislabelVariant,
    "rate_50.jsonl": MislabelVariant,
}


def validate_jsonl(path: Path, model: type[BaseModel]) -> list[str]:
    """Return a list of error strings ("<file>:<line>: <msg>"); empty means valid."""
    errors: list[str] = []
    with path.open(encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if not line.strip():
                errors.append(f"{path}:{i}: empty line")
                continue
            try:
                model.model_validate(json.loads(line))
            except Exception as e:  # noqa: BLE001 - report every failure
                errors.append(f"{path}:{i}: {e}")
    return errors


# ------------------------------------------------------------------ external datasets (Phase 9)

class WikiContradictPair(_Record):
    pair_id: str
    passage_a: str
    passage_b: str
    question: str
    answer_a: str
    answer_b: str
    conflict_type: str
    original_id: str


class ClarkDocument(_Record):
    doc_id: str
    timestamp: str
    text: str


class ClarkQuestion(_Record):
    question_id: str
    question: str
    answer: str
    answer_valid_from: str | None
    answer_valid_to: str | None


class Text2KGSentence(_Record):
    sentence_id: str
    sentence: str
    ontology_id: str
    gold_triples: list[dict]


SCHEMA_BY_DIR: dict[str, dict[str, type[BaseModel]]] = {
    "wikicontradict": {"pairs.jsonl": WikiContradictPair},
    "clark": {"documents.jsonl": ClarkDocument, "questions.jsonl": ClarkQuestion},
    "text2kgbench": {"sample.jsonl": Text2KGSentence},
}


def schema_for(path: Path, processed_root: Path) -> type[BaseModel] | None:
    """Schema by top-level folder under data/processed, then by file name (k8s uses SCHEMA_BY_FILE)."""
    top = path.relative_to(processed_root).parts[0]
    if top in SCHEMA_BY_DIR:
        return SCHEMA_BY_DIR[top].get(path.name)
    return SCHEMA_BY_FILE.get(path.name)
