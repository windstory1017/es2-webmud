"""虎刀門鬼才（使用者指示，2026-12-30）：第一追不補刀，第二追補刀傷害減半，內功力道上限一律「氣 × 500」。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_only_second_follow_up_gets_half_damage_extra():
    src = _src("daemon/skill/tiger-blade.c")
    assert "ghost_extra(me, opponent, second_follow);" in src
    assert "ghost_extra(me, opponent, first_follow);" not in src
    assert "damage = damage / 2;" in src


def test_force_cap_is_500_for_everyone():
    src = _src("adm/daemons/combatd.c")
    assert "kee_required = force_bonus / 500;" in src
    assert "if( userp(me) && kee_required > 0 ) {" in src
    for f in MUD.rglob("*.c"):
        text = f.read_text(encoding="utf-8", errors="replace")
        assert "no_force_cap" not in text and "force_cap" not in text, f
