"""玩家停用招架（disable parry）時完全不格擋，也不提招架（使用者指示，2026-12-29）。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_disabled_parry_returns_before_any_parry_effect():
    src = _src("feature/char/combat.c")
    body = src[src.index("private int parry_attack(int strength, object from)\n{"):]
    body = body[:body.index("\n}\n")]
    guard = 'if( userp(this_object()) && !skill_mapped("parry") ) return 0;'
    assert guard in body
    at = body.index(guard)
    for later in ("招架不住", "restored_parry_gain", "defense_gin_cost", 'set_temp("parry_result"'):
        assert at < body.index(later)


def test_no_parry_wording_when_parry_disabled():
    src = _src("adm/daemons/combatd.c")
    assert src.count("$n招架不及") == 1
    line = src.index('me->add_combat_message( "﹐$n招架不及" );')
    cond = src[:line].rstrip().splitlines()[-1]
    assert '!userp(victim) || victim->skill_mapped("parry")' in cond
