# フラカン 39382・45034：イープラスの残りの公演の枠を足す → 会場・会期を直す → 番人（commit は別）
import io, os, subprocess, sys, time
os.chdir('C:/Users/user/oshinavi'); sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
env = dict(os.environ, PYTHONIOENCODING='utf-8')
def run(c):
    r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    print('##', ' '.join(c)[-60:], 'rc', r.returncode, r.stdout[-900:], r.stderr[-300:]); return r.returncode
run([sys.executable, 'tools/add_eplus_tour_shows.py', '--apply', '--report', 'tmp/x1229/fk_report.txt'])
NEW = {
 39382: ('金沢AZ／長野CLUB JUNK BOX／LIQUIDROOM／富山MAIRO／新潟GOLDEN PIGS BLACK STAGE／梅田Shangri-La／盛岡Club Change／KLUB COUNTER ACTION', '2027-06-20', '2026年10月24日(土)〜2027年6月20日(日) 全国ツアー'),
 45034: ('CLUB CHAOS', '2027-06-24', '2027年1月19日(火)〜2027年6月24日(木) 全国ツアー')}
LK = 'tmp/x1112/index.lock'
while True:
    try: fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'fk_add'); os.close(fd); break
    except FileExistsError: time.sleep(5)
try:
    s = io.open('index.html', encoding='utf-8', newline='').read(); a, z, E = C.locate(s)
    for e in E:
        if e['id'] in NEW:
            v, d, l = NEW[e['id']]
            print('前', e['id'], e['date'], e['dateLabel'], e['prefecture'], len(e['tickets']), e['venue'])
            assert e['venue'].endswith('）') and v.split('／')[0] not in e['venue']
            e['venue'] = e['venue'][:-1] + '／' + v + '）'; e['date'] = d; e['dateLabel'] = l; e['prefecture'] = '全国'
    new = s[:a] + C.dump(E, True) + s[z:]; C.check(s, new, E)
    io.open('index.html', 'w', encoding='utf-8', newline='').write(new)
finally: os.remove(LK)
run([sys.executable, 'tools/reconcile_eplus.py', '--ids', '39382,45034'])
run([sys.executable, 'tools/gate_fields.py']); run(['node', 'tools/gate_badge_render.js'])
