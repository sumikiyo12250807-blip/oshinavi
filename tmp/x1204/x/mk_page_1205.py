# -*- coding: utf-8 -*-
# 12/5発売の X → all_1205.txt ＋ 携帯で読む確認ページ xcheck_1205.html（x1203 の mk_page_1203 の形を写す）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1201/x/mk_page_1202.py', encoding='utf-8').read()
s = s.replace("'C:/Users/user/oshinavi/tmp/x1201/x/'", "'C:/Users/user/oshinavi/tmp/x1204/x/'")
s = s.replace('page_notes_1202', 'page_notes_1205').replace('page_vids_1202', 'page_vids_1205')
s = s.replace("'12/2発売 確認用'", "'12/5発売 確認用'").replace("'all_1202'", "'all_1205'").replace("'xcheck_1202'", "'xcheck_1205'")
s = s.replace("'12/2(水)発売の X %d本'", "'12/5(土)発売の X %d本'")
s = s.replace("chk = s.replace('x1201', '')", "chk = s.replace('x1204', '')")
assert 'x1201/x/' not in s, [l for l in s.splitlines() if 'x1201/x/' in l]
exec(compile(s, 'page', 'exec'))
