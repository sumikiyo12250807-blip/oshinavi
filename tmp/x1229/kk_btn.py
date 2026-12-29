# こくちーずプロのボタン：①絵（btn_icon_0916 に1行）②画面（CSS・linkDefs・画像の表・VENDOR_TICKET_KEYS）③クリックの数え・二重の見張り
import io, os, shutil, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def sub1(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
def edit(p, a, b, mark):
    t = io.open(p, encoding='utf-8', newline='').read()
    if mark in t: return
    io.open(p, 'w', encoding='utf-8', newline='').write(sub1(t, a, b))
p = 'tmp/btn/btn_icon_0916.py'; t = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in t else '\n'
edit(p, "    'corich': ('corich_logo', 'CoRich', 'ticket')," + nl, "    'corich': ('corich_logo', 'CoRich', 'ticket')," + nl + "    # 2026-12-29 こくちーずプロ（講演会・12/2 すちこ OK の集め先）" + nl + "    'kokuchpro': ('kokuchpro_logo', 'こくちーず', 'ticket')," + nl, "'kokuchpro'")
r = subprocess.run([sys.executable, p, 'kokuchpro'], capture_output=True, text=True, encoding='utf-8', errors='replace', env=env); print(r.returncode, r.stdout, r.stderr[-300:]); assert r.returncode == 0
shutil.copyfile('tmp/btn_tpl/kokuchpro_logo_88.png', 'img/btn2_kokuchpro.png')
edit('tools/click_track.py', 'nodamap|corich/', 'nodamap|corich|kokuchpro/', 'kokuchpro')
edit('tools/gate_cross_vendor_dup_lib.py', "'corich', 'official'", "'corich', 'kokuchpro', 'official'", 'kokuchpro')
CSS = '    .btn-corich {\r\n      background: rgba(200, 70, 110, 0.15);\r\n      color: #ff8fb0;\r\n      border: 1px solid rgba(200, 70, 110, 0.35);\r\n    }\r\n'
LD = '      { key: "corich",   label: "CoRich",           cls: "btn-corich",   icon: "🎭" },\r\n'
IM = '      "CoRich": "img/btn2_corich.png",\r\n'
VK = '"corich", "official"];'
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'kk_btn'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    h = io.open('index.html', encoding='utf-8', newline='').read(); E0 = C.load(h)
    if 'key: "kokuchpro"' not in h:
        h = sub1(h, CSS, CSS + '\r\n    /* 2026-12-29 こくちーずプロ（講演会・トークショー） */\r\n    .btn-kokuchpro {\r\n      background: rgba(230, 180, 40, 0.15);\r\n      color: #ffd76a;\r\n      border: 1px solid rgba(230, 180, 40, 0.35);\r\n    }\r\n')
        h = sub1(h, LD, LD + '      /* 2026-12-29 こくちーずプロ＝講演会・トークショーの告知ページ（申込はそのページの中） */\r\n      { key: "kokuchpro", label: "こくちーず",      cls: "btn-kokuchpro", icon: "🎤" },\r\n')
        h = sub1(h, IM, IM + '      "こくちーず": "img/btn2_kokuchpro.png",\r\n')
        h = sub1(h, VK, '"corich", "kokuchpro", "official"];')
        assert C.load(h) == E0 and '\r\r\n' not in h
        io.open('index.html', 'w', encoding='utf-8', newline='').write(h)
    import click_track; print('クリック', click_track.inject_index())
finally: os.remove(LK)
r = subprocess.run(['node', 'tools/gate_badge_render.js'], capture_output=True, text=True, encoding='utf-8', env=env); print(r.returncode, r.stdout[-300:])
