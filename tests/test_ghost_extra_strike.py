"""虎刀門鬼才（使用者指示，2026-12-30）：第一追不補刀，第二追補刀傷害減半；開 overpower 時內功力道上限「氣 × 600」，其他一律「氣 × 500」。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_only_second_follow_up_gets_half_damage_extra():
    src = _src("daemon/skill/tiger-blade.c")
    assert "ghost_extra(me, opponent, second_follow);" in src
    assert "ghost_extra(me, opponent, first_follow);" not in src
    assert "damage = damage / 2;" in src


def test_ghost_cap_is_600_only_with_overpower_and_default_is_500():
    blade = _src("daemon/skill/tiger-blade.c")
    assert "#define GHOST_FORCE_CAP 600" in blade
    assert ('if( me->query(GHOST_MARK) && me->query("force_ratio") > 100 ) '
            'act["force_cap"] = GHOST_FORCE_CAP;') in blade
    combat = _src("adm/daemons/combatd.c")
    assert 'force_cap = action["force_cap"] > 0 ? action["force_cap"] : 500;' in combat
    assert "if( userp(me) && kee_required > 0 ) {" in combat
    assert "no_force_cap" not in blade + combat
