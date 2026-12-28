"""巫師丟東西跟玩家一樣，不再被綠色小鬼收走（使用者指示，2026-12-29）。"""
from pathlib import Path

DROP = Path(__file__).resolve().parents[1] / "source/upstream/mudlib/cmds/std/drop.c"


def test_wizard_drop_same_as_player():
    src = DROP.read_text(encoding="utf-8")
    assert "wizardp" not in src
    assert "一隻綠色的小鬼" not in src
    assert "$N丟下一%s$n。" in src
