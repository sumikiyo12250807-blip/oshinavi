# dup_slot のうち「〜締切」と「発売〜締切」が混ざった組だけ（見るだけ）→ その id をぴあと照らす
import io, subprocess, sys
src = io.open('tmp/x0101/dup_slot.py', encoding='utf-8').read().split("print(len(hit)")[0]
exec(compile(src, 'dup_slot', 'exec'))
mix = [h for h in hit if any('発売〜' in x or '発売 〜' in x for x in h[3]) and any(x.startswith('〜') for x in h[3])]
print('混ざった組', len(mix), '／カード', len({h[0] for h in mix}))
for h in mix: print(h)
ids = sorted({h[0] for h in mix if 'pia.jp' in (h[5] or '')})
print('ぴあの分', ids)
if ids:
    r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/reconcile_pia.py', '--ids', ','.join(map(str, ids))], capture_output=True, text=True, encoding='utf-8')
    print(r.stdout[-5000:], r.stderr[-500:])
