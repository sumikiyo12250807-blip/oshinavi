# -*- coding: utf-8 -*-
# 12/16発売の X → all_1216.txt ＋ 携帯で読む確認ページ xcheck_1216.html（x1214 の mk_page_1215 の形を写す）
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1201/x/mk_page_1202.py', encoding='utf-8').read()
s = s.replace("'C:/Users/user/oshinavi/tmp/x1201/x/'", "'C:/Users/user/oshinavi/tmp/x1215/x/'")
s = s.replace('page_notes_1202', 'page_notes_1216').replace('page_vids_1202', 'page_vids_1216')
s = s.replace("'12/2発売 確認用'", "'12/16発売 確認用'").replace("'all_1202'", "'all_1216'").replace("'xcheck_1202'", "'xcheck_1216'")
s = s.replace("'12/2(水)発売の X %d本'", "'12/16(水)発売の X %d本'")
s = s.replace("chk = s.replace('x1201', '')", "chk = s.replace('x1215', '')")
assert 'x1201/x/' not in s, [l for l in s.splitlines() if 'x1201/x/' in l]
exec(compile(s, 'page', 'exec'))
