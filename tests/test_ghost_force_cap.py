"""鬼才開 overpower 用瘋虎刀法時，內功力道上限是「氣 × 750」，其他人維持「氣 × 500」（使用者指示，2026-12-30）。"""
from pathlib import Path
import re

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_ghost_cap_is_750_and_only_with_overpower():
    src = _src("daemon/skill/tiger-blade.c")
    assert re.search(r"#define GHOST_FORCE_CAP\s+750\b", src)
    assert ('if( me->query(GHOST_MARK) && me->query("force_ratio") > 100 ) '
            'act["force_cap"] = GHOST_FORCE_CAP;') in src


def test_combatd_defaults_to_500_and_has_no_uncapped_path():
    src = _src("adm/daemons/combatd.c")
    assert 'force_cap = action["force_cap"] > 0 ? action["force_cap"] : 500;' in src
    assert "if( userp(me) && kee_required > 0 ) {" in src
    for f in MUD.rglob("*.c"):
        assert "no_force_cap" not in f.read_text(encoding="utf-8", errors="replace"), f
