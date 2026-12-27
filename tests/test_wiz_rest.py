from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "source/upstream/mudlib"


def test_rest_revives_ghost_player_in_room_then_hides():
    s = (ROOT / "cmds/wiz/rest.c").read_text(encoding="utf-8")
    assert "SECURED_WIZARD_COMMAND;" in s
    assert "all_inventory(environment(me))" in s and "userp($1)" in s
    assert 'ob->query("life_form") != "ghost"' in s
    # make_living() 會清空暫存狀態，潛行一定要設在它後面
    assert s.index("CHAR_D->make_living(ob)") < s.index('ob->set_temp("pending/hidden", HIDDEN)')


def test_rest_hidden_ends_when_player_leaves():
    s = (ROOT / "cmds/wiz/rest.c").read_text(encoding="utf-8")
    assert "environment(ob) == watching[ob]" in s
    assert 'ob->delete_temp("pending/hidden")' in s
    # 一般走路由 go 清掉整組 pending
    assert 'me->set_temp("pending", 0);' in (ROOT / "cmds/std/go.c").read_text(encoding="utf-8")
