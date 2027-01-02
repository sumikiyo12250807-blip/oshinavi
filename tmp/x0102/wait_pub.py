# noon0102.txt に push の結果（公開の確認・止まった印）が出るまで最大9分見届ける（読むだけ）
import io, sys, time
sys.stdout.reconfigure(encoding='utf-8')
t0 = time.time(); k = sys.argv[1] if len(sys.argv) > 1 else '手元の最終更新'
while time.time() - t0 < 560:
    L = io.open('tmp/x0102/noon0102.txt', encoding='utf-8').read().splitlines()
    i = max(n for n, l in enumerate(L) if 'push の窓' in l)
    if any(k in l or 'push_failed' in l for l in L[i:]): break
    time.sleep(3)
print(time.strftime('%H:%M:%S')); print('\n'.join(L[i:]))
