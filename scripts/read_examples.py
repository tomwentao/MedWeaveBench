"""Validate English (default) and bilingual source MedWeaveBench public10 datasets."""
from pathlib import Path
import collections, hashlib, json, math, re

root = Path(__file__).resolve().parents[1]
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

def check_release(rid: str, expected_lang: str, require_no_cjk: bool):
    def rows(name):
        return [json.loads(x) for x in (root / "data" / rid / name).read_text(encoding="utf-8").splitlines() if x.strip()]
    t = rows("tasks.jsonl")
    o = rows("model_outputs.jsonl")
    assert len(t) == 10 and len(o) == 90
    ids = {r["example_id"] for r in t}
    assert len(ids) == 10 and len({(r["example_id"], r["model"]) for r in o}) == 90
    assert collections.Counter(r["example_id"] for r in o) == {x: 9 for x in ids}
    assert all(r["release_id"] == rid and r["schema_version"] == "medweavebench.public-examples.v2" for r in t + o)
    assert all(r["language"] == expected_lang for r in t + o)
    assert all(r["judge"] == "gpt-6-sol" and r["judge_round"] == 2 for r in o)
    assert sum(r["score"] is not None for r in o) == 87 and sum(r["score"] is None for r in o) == 3
    assert sum(r["zero"] for r in o) == 3 and sum(r["deterministic_empty_zero"] for r in o) == 2
    assert all(r["valid"] == (r["score"] is not None) for r in o)
    assert all(r["score"] is None or (math.isfinite(r["score"]) and 0 <= r["score"] <= 1) for r in o)
    for r in o:
        for a in r["submission_artifacts"]:
            fpath = root / a["file"]
            assert hashlib.sha256(fpath.read_bytes()).hexdigest() == a["sha256"], f"SHA mismatch: {a['file']}"
            assert fpath.read_text(encoding="utf-8") == a["text"], f"Text mismatch: {a['file']}"
    for r in t:
        assert all(c["weight"] == float(c["native_weight"]) for c in r["rubrics"])
        assert not any("points" in c for c in r["rubrics"])
        for ref in r["reference_answers"]:
            fpath = root / ref["file"]
            assert hashlib.sha256(fpath.read_bytes()).hexdigest() == ref["text_sha256"], f"Ref SHA mismatch: {ref['file']}"
    if require_no_cjk:
        for r in t:
            assert not CJK_RE.search(json.dumps(r, ensure_ascii=False)), f"CJK found in EN task {r['example_id']}"
        for r in o:
            assert not CJK_RE.search(json.dumps(r, ensure_ascii=False)), f"CJK found in EN output {r['example_id']}/{r['model']}"
    return {"tasks": len(t), "outputs": len(o), "valid": 87, "missing": 3, "zeros": 3, "empty_zeros": 2}, set(t[0].keys()), set(o[0].keys())

res_en, t_en_k, o_en_k = check_release("public10-20261230-en", "en", require_no_cjk=True)
res_zh, t_zh_k, o_zh_k = check_release("public10-20261230-zh", "zh", require_no_cjk=False)
assert t_en_k == t_zh_k, f"Task schema mismatch: {t_en_k ^ t_zh_k}"
assert o_en_k == o_zh_k, f"Output schema mismatch: {o_en_k ^ o_zh_k}"
print(json.dumps({"en": res_en, "zh": res_zh}, ensure_ascii=False))
