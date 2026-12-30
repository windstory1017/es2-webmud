"""虎刀門鬼才的追擊（使用者指示，2026-12-30）：兩次追擊打中都補一刀、傷害相同；第二追機率看膽識（50%～70%）；
強盛勢時追擊的傷害加成是瘋虎功 ÷ 10；開 overpower 時內功力道上限「氣 × 750」，其他一律「氣 × 500」。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_both_follow_ups_get_full_damage_extra():
    src = _src("daemon/skill/tiger-blade.c")
    assert "ghost_extra(me, opponent, first_follow);" in src
    assert "ghost_extra(me, opponent, second_follow);" in src
    assert "damage / 2" not in src


def test_second_follow_up_chance_only_for_ghost():
    src = _src("daemon/skill/tiger-blade.c")
    assert 'if( ghost && random(100) >= second_chase_chance(me) ) return;' in src
    assert 'int chance = 50 + (me->query_attr("cor") - 30) * 2 / 3;' in src
    assert 'if( chance < 50 ) return 50;' in src
    assert 'return chance > 70 ? 70 : chance;' in src


def test_chase_uses_smaller_powerup_bonus_and_restores_it():
    blade = _src("daemon/skill/tiger-blade.c")
    force = _src("daemon/skill/tiger_force.c")
    assert 'me->set_temp("tiger_force/chase_cut", damage_bonus - sk / 10);' in force
    assert 'me->delete_temp("tiger_force/chase_cut");' in force
    assert blade.count('me->add_temp("apply/damage", -cut);') == 1
    assert blade.count('me->add_temp("apply/damage", cut);') == 1


def test_ghost_cap_is_750_only_with_overpower_and_default_is_500():
    blade = _src("daemon/skill/tiger-blade.c")
    assert "#define GHOST_FORCE_CAP 750" in blade
    assert ('if( me->query(GHOST_MARK) && me->query("force_ratio") > 100 ) '
            'act["force_cap"] = GHOST_FORCE_CAP;') in blade
    combat = _src("adm/daemons/combatd.c")
    assert 'force_cap = action["force_cap"] > 0 ? action["force_cap"] : 500;' in combat
    assert "if( userp(me) && kee_required > 0 ) {" in combat
    assert "no_force_cap" not in blade + combat
