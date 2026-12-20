# -*- coding: utf-8 -*-
# 12/20 昼の便の裏の作業が 16時前にメモリ不足で止められた（reconcile_eplus --third の途中・鍵なし・index.html は保存済み）
#  ＝ noon20.py の 3)〜4b)（e+ の照合 → 直し → 公演の抜け → ぴあの見直し）だけを noon20b.py に写して回し直す（push はしない＝夜 19:45）
import io
D = 'C:/Users/user/oshinavi/tmp/x1220/'
L = io.open(D + 'noon20.py', encoding='utf-8').read().split('\n')
a = next(i for i, l in enumerate(L) if l.startswith('# 1) e+ 今日発売'))
b = next(i for i, l in enumerate(L) if l.startswith('# 3) e+ 3分の1の照合'))
s = '\n'.join(L[:a] + ['# （noon20b：1)〜2b) は昼に済んだ＝ここから）'] + L[b:])
s = s.replace("'noon20.txt'", "'noon20b.txt'").replace("'noon20.done'", "'noon20b.done'")
s = s.replace("# 12/20 昼の便（push は 13:31 から）：noon17 の写し", "# 12/20 昼の便のつづき（noon20.py がメモリ不足で止められた・3) から）", 1)
assert 'push_noon()' not in s and "run(['tools/reconcile_eplus.py', '--third']" in s
io.open(D + 'noon20b.py', 'w', encoding='utf-8').write(s)
print('ok')
