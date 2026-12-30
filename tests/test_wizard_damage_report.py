"""巫師打人時顯示傷害值，只有巫師本人看得到（使用者指示，2026-12-30）。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_report_is_private_and_wizard_only():
    src = _src("adm/daemons/combatd.c")
    body = src[src.index("void report_damage("):]
    body = body[:body.index("\n}\n")]
    assert "!wizardp(me)" in body
    assert "tell_object(me," in body
    assert "message_vision" not in body


def test_fight_reports_once_after_the_combat_message():
    src = _src("adm/daemons/combatd.c")
    hold = src.index('me->set_temp("damage_report_hold", 1);')
    hit = src.index("weapon->inflict_damage(strength, victim)")
    release = src.index('me->delete_temp("damage_report_hold");')
    shown = src.index("message_vision( msg, me, victim, 1);")
    report = src.index("report_damage(me, victim, damage);")
    assert hold < hit < release < shown < report


def test_other_damage_is_reported_by_receive_damage():
    src = _src("feature/char/combat.c")
    assert '!attacker->query_temp("damage_report_hold")' in src
    assert "COMBAT_D->report_damage(attacker, this_object(), damage);" in src
