# -*- coding: utf-8 -*-
# 12/2発売の X → all_1202.txt ＋ 携帯で読む確認ページ xcheck_1202.html（x1130 の mk_page_1201 の形）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1129/x/mk_page_1130.py', encoding='utf-8').read()
s = s.replace("X = 'C:/Users/user/oshinavi/tmp/x1129/x/'", "X = 'C:/Users/user/oshinavi/tmp/x1221/x/'")
s = s.replace("page_notes_1130", "page_notes_1222").replace("page_vids_1130", "page_vids_1222")
s = s.replace("s.replace(\"X = 'C:/Users/user/oshinavi/tmp/x1120/x/'\", \"X = 'C:/Users/user/oshinavi/tmp/x1129/x/'\")",
              "s.replace(\"X = 'C:/Users/user/oshinavi/tmp/x1120/x/'\", \"X = 'C:/Users/user/oshinavi/tmp/x1221/x/'\")")
s = s.replace("'11/30発売 確認用'", "'12/22発売 確認用'").replace("'all_1130'", "'all_1222'").replace("'xcheck_1130'", "'xcheck_1222'")
s = s.replace("'11/30(月)発売の X %d本'", "'12/22(火)発売の X %d本'")
s = '\n'.join(l for l in s.split('\n') if not l.startswith('#'))
chk = s.replace('x1221', '')
assert 'x1129' not in s and '1130' not in chk, [l for l in s.splitlines() if '1130' in l.replace('x1201', '') or 'x1129' in l]
exec(compile(s, 'page', 'exec'))
