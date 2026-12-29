"""投胎不算建立角色的次數，只有新帳號才算（使用者指示，2026-12-29）。"""
from pathlib import Path

SRC = (Path(__file__).resolve().parents[1]
       / "source/upstream/mudlib/adm/daemons/logind.c").read_text(encoding="utf-8")


def test_only_new_account_is_counted():
    body = SRC[SRC.index("private void init_new_body(object link, object user) {"):]
    body = body[:body.index("\n}")]
    guard = 'if (!link->query("creation_time") && !link->query("reincarnating"))'
    assert guard in body
    assert body.index(guard) < body.index("count_creation(")
    assert SRC.count("count_creation(query_ip_number(") == 1


def test_limit_unchanged():
    assert "#define SPAM_WINDOW\t1800" in SRC
    assert "#define SPAM_LIMIT\t10" in SRC
