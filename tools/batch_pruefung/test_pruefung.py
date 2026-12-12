import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pruefung as p


def test_parse_json():
    assert p.parse_json('```json\n{"a": 1}\n```') == {"a": 1}
    assert p.parse_json('Text {"a": 2} Ende') == {"a": 2}
    assert p.parse_json("kein json") is None


def test_plan_und_anfragen():
    n = p.finde_notizen()
    assert n
    s = p.schaetze(n[:5], p.DEFAULT_MODEL)
    assert s["kosten_usd_obergrenze"] >= s["kosten_usd_erwartet"] >= 0
    r = p.baue_anfragen(n[:3], p.DEFAULT_MODEL)
    assert all(len(x["custom_id"]) <= 64 for x in r)
    assert r[0]["params"]["system"][0]["cache_control"] == {"type": "ephemeral"}
