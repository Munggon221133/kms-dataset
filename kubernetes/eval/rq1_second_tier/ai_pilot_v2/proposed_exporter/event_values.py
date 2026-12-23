"""PROPOSED, not used by any existing tool: event-specific values for the fact export in tools/select_facts.py."""

def event_values(expected):
    """expected: the expected.json contents of ONE fact's events.
    Returns (new_value, new_value_by_event). new_value is the superseding value; additive events change nothing and are left out."""
    by_event = {x["event_id"]: x["fact"]["new_value"] for x in expected if x["expected_classification"] != "additive"}
    superseding = {by_event[x["event_id"]] for x in expected if x["expected_classification"] == "superseding"}
    if len(superseding) != 1:
        raise ValueError(f"expected one superseding value, found {sorted(superseding)}")
    return superseding.pop(), by_event
