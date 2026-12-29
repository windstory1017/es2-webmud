"""更新或刪除房間時，忙碌的玩家不會跟著房間一起被刪掉（使用者指示，2026-12-29）。"""
from pathlib import Path

MUD = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def _src(rel):
    return (MUD / rel).read_text(encoding="utf-8")


def test_evacuate_halts_then_forces_before_moving():
    src = _src("obj/user.c")
    body = src[src.index("string evacuate (mixed dest, int no_halt) {"):]
    body = body[:body.index("\n}\n")]
    assert body.index("INTR_HALT") < body.index("abort_action();") < body.index("move(dest, 1)")


def test_destructed_room_saves_and_evacuates_player():
    src = _src("obj/user.c")
    body = src[src.index("private int move_or_destruct (object dest) {"):]
    body = body[:body.index("\n}\n")]
    assert body.index("save()") < body.index("evacuate(VOID_OB)")


def test_update_stops_before_destruct_when_player_cannot_leave():
    src = _src("cmds/wiz/update.c")
    main = src[src.index("int main(object me, string file)"):]
    guard = "if( !evacuate_players(inv, obj, file) ) return 1;"
    assert main.index(guard) < main.index("destruct(obj);", main.index(guard))
    assert "ob->save();" in src and "移不走的原因" in src
