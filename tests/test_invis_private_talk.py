"""巫師隱形時，幫派、密語、隊伍說話照樣送達，送完恢復隱形（使用者指示，2026-12-29）。"""
from pathlib import Path

import pytest

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_invis_lifted_only_while_sending():
    src = _src("daemon/misc/private_talk.c")
    off = src.index('me->set("invis", 0);')
    send = src.index("catch(message(msgclass, msg, target))")
    on = src.index('me->set("invis", invis);')
    assert off < send < on
    # 沒有 euid 會被 obj/user.c 的 set() 保護擋下，整句話送不出去
    assert "seteuid(getuid());" in src[:off]


@pytest.mark.parametrize("rel, sends", [
    ("cmds/std/tell.c", ['send(me, "tell_object", sprintf("%s告訴你']),
    ("cmds/std/reply.c", ['send(me, "tell_object", sprintf("%s(%s)回答你']),
    ("cmds/std/team.c", ['send(me, "team", HIW "【隊伍】"']),
    ("obj/clan_mark.c", ['send(me, "system", HIY"【"']),
])
def test_private_talk_goes_through_shared_sender(rel, sends):
    src = _src(rel)
    assert "seteuid(getuid());" in src    # 沒有 euid 就載入不了 PRIVATE_TALK
    assert '#define PRIVATE_TALK "/daemon/misc/private_talk"' in src
    for s in sends:
        assert "PRIVATE_TALK->" + s in src


def test_clan_chat_never_sends_directly():
    assert 'message("system"' not in _src("obj/clan_mark.c")
