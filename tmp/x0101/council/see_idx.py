# さっきの記録に一緒に入った index.html の変わった所を見る（読むだけ）
import io, json, subprocess, sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import compact_events as C
g = lambda r: {e['id']: e for e in C.load(subprocess.run(['git', 'show', r + ':index.html'], capture_output=True).stdout.decode('utf-8'))}
a, b = g('HEAD~1'), g('HEAD'); print('前', len(a), '後', len(b), '消えた', sorted(set(a) - set(b)), '増えた', sorted(set(b) - set(a)))
for i in b:
    if i in a and a[i] != b[i]:
        x, y = [t['type'] for t in a[i]['tickets']], [t['type'] for t in b[i]['tickets']]
        print(i, b[i]['name'][:34], '枠', len(x), '→', len(y), '| 抜け', [t[:60] for t in x if t not in y][:3], '| 足し', [t[:60] for t in y if t not in x][:3])
