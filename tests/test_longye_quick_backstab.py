"""瑯夷派快 b 與蝶影迷蹤步（hide）的定案數值（使用者定案，2026-12-16，docs/martial_arts/瑯夷派_快速背刺.md）。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / 'source' / 'upstream' / 'mudlib'


def read(rel):
    return (MUD / rel).read_text(encoding='utf-8')


def test_quick_backstab_rules():
    s = read('cmds/std/backstab.c')
    assert '#define QUICK_RATE              120' in s
    assert '#define QUICK_DAMAGE            70' in s
    assert 'if( me->query_temp("backstab_quick") ) dmg = dmg * QUICK_DAMAGE / 100;' in s
    assert 'me->add_temp("apply/damage", - dmg);' in s
    assert 'me->skill_mapped("force") == "longyeforce"' in s and 'me->query_temp("longyeforce/darkpower")' in s
    body = s[s.index('int quick_backstab(object me, object victim)\n{'):]
    assert '/ 10000 * QUICK_RATE / 100;' in body and 'roll >= chance' in body and 'caught_backstab(me, victim);' in body
    assert '成功地來到' in body and 'DOIT_COUNTDOWN' in body
    caught = s[s.index('void caught_backstab(object me, object victim)\n{'):]
    assert 'me->start_busy(3);' in caught and 'victim->attack(me)' in caught


def test_butterfly_hide():
    s = read('daemon/skill/butterfly-steps.c')
    assert 'act != "hide"' in s and '"disappear"' not in s
    assert 'me->skill_mapped("force") != "longyeforce"' in s and 'me->skill_mapped("dodge") != "butterfly-steps"' in s
    assert '蝶影幻步需搭配瑯夷派內功才能施展蝶影迷蹤步。' in s
    assert 'perform butterfly-steps:hide' in read('docs/help/butterfly-steps.txt')


def test_quick_backstab_needs_concentrate_and_works_in_combat():
    s = read('cmds/std/backstab.c')
    cond = s[s.index('int can_quick_backstab(object me)\n{'):]
    assert 'mapp(me->query_condition("concentrate"))' in cond
    # 只在戰鬥中生效；非戰鬥中走一般背刺（使用者定案，2026-12-27）。
    assert '&& me->is_fighting()' in cond
    assert '!can_quick_backstab(me) )\n        return notify_fail("你已經在戰鬥中了。\\n");' in s
    assert 'me->is_fighting() && !me->query_temp("backstab_quick")' in s
    assert 'fatigue' not in s[s.index('int quick_backstab(object me, object victim)\n{'):]
