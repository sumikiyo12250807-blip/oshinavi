# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s else '\n'
add = nl.join([
 '- 🌙 1/1 6:27 携帯への知らせは1回試して送られなかった（画面が開いているため）＝1/5 のお話2つの OK 待ち。鎖は動いている（5:32 から Bリーグを集めている途中・残り＝CoRich → FANY → e+ → 県）。新着に TIGET 65件（74860〜74924・番人 食い違い0）・チケットペイ 1件が増えた',
 '  - 🔎 見つけた（まだ直していない）：TIGET の枠だけ、2027年の公演日に「R9年」が付いていない＝5,452枠（ほかの売り場は付いている・e+ に8枠だけ付いていない分がある）。前からの形で、夜中に壊れたのではない（12/31 23:44 の時点で 5,339枠）。build_tiget_entries.py に R9年 を付ける所がない。数え方＝tmp/x0101/tiget_r9.py。🚨 tmp/x1231/fix_dup0101.py --apply を回すと夜中の65枚だけに付いて形がばらばらになる＝回さない',
 '  - ❓ 夜に聞くリスト（R9年 の質問と一緒に）：年明けも付けたままなら TIGET にも付けてそろえる／外すなら TIGET の形に全部そろえる',
]) + nl
h = '- 🎵📌 **いまの歌詞＝2027/1/5'
assert s.count(h) == 1 and '1/1 6:27 携帯への知らせ' not in s
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s.replace(h, add + h))
io.open('tmp/x0101/msg_0627.txt', 'w', encoding='utf-8').write(
 '1/1 朝（commit だけ）：6:27 の見回りの記録・TIGET の枠に R9年 が付いていないことを数えた（直しはまだ）\n\n'
 'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n'
 'Claude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
print('ok')
