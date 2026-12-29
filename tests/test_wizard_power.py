"""巫師 power 指令：五項屬性 +30、霸甲霸氣合計各 +60、五分鐘（使用者指示，2026-12-29）。"""
from pathlib import Path
import re

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def test_power_bonus_and_duration():
    src = (MUD / "cmds/arch/power.c").read_text(encoding="utf-8")
    apply = src[src.index('"apply": (['):src.index('"until"')]
    assert set(re.findall(r'"(\w+)": ATTR', apply)) == {"str", "cor", "int", "wis", "cps"}
    assert set(re.findall(r'"(\w+)": COMBAT', apply)) == {"attack", "defense", "damage", "armor"}
    assert re.search(r"#define ATTR\s+30\b", src) and re.search(r"#define COMBAT\s+60\b", src)
    assert re.search(r"#define DURATION\s+300\b", src)
    assert "SECURED_ARCH_COMMAND" in src


def test_power_effect_uses_shared_timer():
    src = (MUD / "daemon/condition/wizard_power.c").read_text(encoding="utf-8")
    assert 'inherit "/daemon/condition/wuto_effect";' in src
