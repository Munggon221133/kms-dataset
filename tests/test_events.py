import tiktoken

from kmsdata.config import load_config
from kmsdata.events import (Commit, FileChange, FileDiff, classify, match_units, revert_targets,
                            strip_link_urls, token_change)

ENC = tiktoken.get_encoding("o200k_base")


def _u(uid, h, t="paragraph", parent=None):
    return {"unit_id": uid, "unit_type": t, "content_hash": h, "parent_id": parent}


def test_token_change():
    assert token_change("a b c\nsame line", "a b c\nsame line", ENC) == 0
    assert token_change("alpha\nbeta", "alpha\ngamma", ENC) > 0


def test_match_units_insert_does_not_shift_changes():
    old = [_u("d#s#p1", "A"), _u("d#s#p2", "B")]
    new = [_u("d#s#p1", "X"), _u("d#s#p2", "A"), _u("d#s#p3", "B")]
    m = match_units(old, new, "d", "d")
    assert m == {"modified_old": [], "modified_new": [], "added": ["d#s#p1"], "deleted": []}


def test_match_units_modify_and_rename():
    old = [_u("old.md#s#p1", "A"), _u("old.md#s#p2", "B")]
    new = [_u("new.md#s#p1", "A"), _u("new.md#s#p2", "C")]
    m = match_units(old, new, "old.md", "new.md")
    assert m["modified_old"] == ["old.md#s#p2"] and m["modified_new"] == ["new.md#s#p2"]


def test_strip_link_urls():
    assert strip_link_urls("[a](/x/) and <a href='/y'>b</a>") == strip_link_urls("[a](/z/) and <a href='/w'>b</a>")


def _commit(title="Fix", sha="s1", changes=1):
    c = Commit(sha, ["p"], "2022-01-01T00:00:00+00:00", "bot", f"Merge pull request #123 from user/x", title)
    c.changes = [FileChange("M", "a", "a", "o", "n")] * changes
    return c


def _diff(tokens, body_same=False, same_wo_links=False, status="M"):
    return FileDiff(FileChange(status, "a.md", "a.md", "o", "n"), None, None, [], [], "old", "new",
                    {}, tokens, body_same, same_wo_links)


def test_classify_rules():
    cfg = load_config()
    rv = (set(), set(), set())
    assert classify(_commit(), [], cfg, rv)[0] == ["out_of_scope"]
    assert classify(_commit(), [_diff(0, body_same=True)], cfg, rv)[0][0] == "format_only"
    assert classify(_commit(), [_diff(3, same_wo_links=True)], cfg, rv)[0][0] == "link_only"
    assert classify(_commit(), [_diff(2)], cfg, rv)[0] == ["trivial"]
    assert classify(_commit(), [_diff(50)] * 11, cfg, rv)[0] == ["bulk"]
    assert classify(_commit(), [_diff(50), _diff(40)], cfg, rv)[0] == []
    c = _commit(changes=0)
    assert classify(c, [], cfg, rv)[0][0] == "merge"


def test_revert_detection():
    orig = _commit("Add sidecar docs", "s1")
    rev = _commit('Revert "Add sidecar docs"', "s2")
    rev2 = _commit("Reverts PR 56329 which targeted the wrong branch", "s3")
    is_rev, prs, titles = revert_targets([orig, rev, rev2])
    assert is_rev == {"s2", "s3"} and 56329 in prs and "Add sidecar docs" in titles
    cfg = load_config()
    assert "revert" in classify(orig, [_diff(50), _diff(40)], cfg, (is_rev, prs, titles))[0]
