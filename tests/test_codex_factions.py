"""玩家圖鑑：每個有說明檔的門派都要有門派分類，說明檔列的技能都要收錄（漏了會讓玩家在圖鑑上找不到）。"""
import importlib.util
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope='module')
def codex(tmp_path_factory):
    spec = importlib.util.spec_from_file_location('bpc', ROOT / 'tools/build_player_codex.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = tmp_path_factory.mktemp('codex') / 'codex.html'
    mod.main(out)
    html = out.read_text(encoding='utf-8')
    data, _ = json.JSONDecoder().raw_decode(html[html.index('"areas":[') - 1:])
    return mod, data


def test_every_faction_help_has_faction_card(codex):
    mod, data = codex
    want = set()
    for f in mod.HELP_DIR.glob('*.*.txt'):
        first = f.read_text(encoding='utf-8').split('\n', 1)[0]
        m = re.match(r'○\s*(.+)資料\s*$', first)
        if m and not f.stem.startswith('race.'):
            want.add(m.group(1))
    assert want - {f['name'] for f in data['factions']} == set()


def test_faction_help_skills_are_listed(codex):
    mod, data = codex
    skills = {s['id']: s for s in data['skills']}
    names = {s['name'] for s in data['skills']}
    basics = {s['name'] for s in data['skills'] if s['basic']}
    help_skills = mod.help_faction_skills(mod.load_help(), mod.puzzle_skills())
    zh = {c: mod.bc.zh(c) for codes in help_skills.values() for c in codes if mod.bc.zh(c) != c}
    assert set(zh.values()) - names == set()
    for f in data['factions']:
        have = {skills[i]['name'] for i in f['skills']}
        want = {zh[c] for c in help_skills.get(f['name'], []) if c in zh} - basics
        assert want - have == set(), f['name']


def test_shared_and_basic_skills(codex):
    _, data = codex
    by_name = {s['name']: s for s in data['skills']}
    assert by_name['潛行伏進之技']['basic']
    owners = lambda n: {f['name'] for f in data['factions'] if by_name[n]['id'] in f['skills']}
    assert owners('茅山法術') == {'幻霧觀', '隱風觀', '靈雲觀'}
    assert owners('移形換影') == {'隱教'}
    assert owners('大悲咒') == {'寶蓮寺', '天月庵'}
    assert owners('善想禪要') == {'白象寺', '寶蓮寺', '天月庵'}
