"""reboot：倒數五分鐘，關閉後約一分鐘由主機自動開回來（使用者指示，2026-12-29）。"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MUD = ROOT / "source/upstream/mudlib"


def read(p):
    return (MUD / p).read_text(encoding="utf-8")


def test_help_says_five_minutes():
    src = read("cmds/arch/reboot.c")
    assert "五分鐘後關閉遊戲" in src and "十五分鐘" not in src


def test_exit_code_makes_host_restart():
    src = read("adm/daemons/logind.c")
    code = int(re.search(r"#define REBOOT_EXIT_CODE (\d+)", src)[1])
    assert code != 0
    wait = int(re.search(r"#define REBOOT_WAIT\s+(\d+)", src)[1])
    unit = (ROOT / "deploy/oracle/setup.sh").read_text(encoding="utf-8")
    assert "Restart=on-failure" in unit
    assert wait + int(re.search(r"RestartSec=(\d+)", unit)[1]) == 60
    assert "shutdown(0)" not in read("obj/npc/demogorgon.c")


def test_login_refused_while_rebooting():
    src = read("adm/daemons/logind.c")
    logon = src[src.index("void logon (object ob) {"):]
    assert logon.index("if (rebooting)") < logon.index("read_file (WELCOME)")


def test_restart_comes_back_and_shutdown_stays_off():
    """restart 結束代碼不是 0（主機自動開回來），shutdown 是 0（不開回來）。"""
    assert re.findall(r"shutdown\(([^)]*)\);", read("cmds/adm/restart.c")) == ["75"]
    assert re.findall(r"shutdown\(([^)]*)\);", read("cmds/adm/shutdown.c")) == ["0"]
