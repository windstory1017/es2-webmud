"""盜賊專用指令 peek（docs/PEEK.md）。"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MUD = ROOT / "source/upstream/mudlib"
SRC = (MUD / "cmds/std/peek.c").read_text(encoding="utf-8")


def test_thief_only_and_wizards_protected():
    assert 'me->query_class() != "thief" && !wizardp(me)' in SRC
    assert 'wizardp(victim) && !wizardp(me)' in SRC


def test_hidden_target_cannot_be_peeked():
    assert '!victim->visible(me)' in SRC


def test_peek_ability_uses_raw_courage():
    assert 'me->gain_score("peek ability", me->query_attr("cor", 1) / 3);' in SRC


def test_help_file_is_shared_and_listed_in_both_factions():
    assert '"/docs/help/peek.txt"' in SRC
    assert "◎ 偷窺伎倆（peek）" in (MUD / "docs/help/peek.txt").read_text(encoding="utf-8")
    for name in ("longye", "yin"):
        text = (MUD / f"docs/help/thief.{name}.txt").read_text(encoding="utf-8")
        assert "相關參考：help peek" in text
