# 投入の道具6本：同名でも公演日が違えば入れるのを既定に（名前×公演日が一致した分は今までどおり止まる）
import glob, io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); o = "ap.add_argument('--same-name-ok', action='store_true')"
for p in ('corich', 'shochiku', 'takarazuka', 'tickebo', 'ticketdive', 'tiget'):
    p = 'tools/inject_%s.py' % p; t = io.open(p, encoding='utf-8', newline='').read(); assert t.count(o) == 1, p
    t = t.replace(o, "ap.add_argument('--same-name-ok', action='store_true', default=True)   # 12/31 既定に＝付け忘れで別の日の公演を外していた（TicketDive 1晩166件・TIGET 110件）")
    compile(t, p, 'exec'); io.open(p, 'w', encoding='utf-8', newline='').write(t)
    r = subprocess.run([sys.executable, '-X', 'utf8', p, '--selftest'], capture_output=True, text=True, encoding='utf-8', errors='replace') if '--selftest' in t else None
    print(p, 'ok', r and (r.returncode, r.stdout[-90:].strip()))
for v in ('tiget', 'tickebo', 'takarazuka'):
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/inject_%s.py' % v, 'tmp/x1230/ov_n/b_%s.json' % v], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(v, r.returncode, r.stdout[-300:], r.stderr[-400:])
