"""巫師 heal 一次清除所有的毒，新增的毒不能漏列（使用者指示，2026-12-29）。"""
from pathlib import Path
import re

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def test_heal_lists_every_poison():
    src = (MUD / "cmds/arch/heal.c").read_text(encoding="utf-8")
    block = src[src.index("POISONS = ({"):src.index("});")]
    listed = set(re.findall(r'^\s*"(\w+)"', block, re.M))
    found = set()
    files = list((MUD / "daemon/condition").glob("*.c")) + list((MUD / "custom/race/condition").glob("*.c"))
    for f in files:
        if "毒發作" in (t := f.read_text(encoding="utf-8")) or "毒性在你體內發作" in t or "weapon_poison\"" in t:
            found.add(f.stem)
    assert len(found) >= 9
    assert listed == found
    assert "delete_condition(cnd)" in src


def test_heal_clears_needle_weakness_and_drunk():
    src = (MUD / "cmds/arch/heal.c").read_text(encoding="utf-8")
    block = src[src.index("AILMENTS = ({"):]
    listed = set(re.findall(r'^\s*"(\w+)"', block[:block.index("});")], re.M))
    weaken = {f.stem for f in (MUD / "daemon/condition").glob("wuto_weaken_*.c")}
    assert listed == weaken | {"drunk"}


def test_heal_temp_keys_match_their_sources():
    src = (MUD / "cmds/arch/heal.c").read_text(encoding="utf-8")
    for key, f in (("taoism/burn", "taoism-spells.c"), ("moon_whip/sapped", "moon_whip.c"),
                   ("celestial/roar_blocked", "celestial_force.c")):
        assert f'"{key}"' in src
        assert f'"{key}"' in (MUD / "daemon/skill" / f).read_text(encoding="utf-8")


def test_heal_wakes_after_restoring_stats():
    src = (MUD / "cmds/arch/heal.c").read_text(encoding="utf-8")
    assert src.index('supplement_stat("HP", 9999)') < src.index("ob->revive();")
