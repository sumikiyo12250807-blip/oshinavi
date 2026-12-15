# plan.md の 12/16 の歌詞の行のすぐ下に、動画と昼の鎖の行を足して commit（改行は CRLF のまま）
import io, os, subprocess
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in s[:2000] else '\n'
key = '「おしなびどっと 12-20 J-POP.mp3」）・残り 20'
i = s.index(key)
j = s.index(nl, i) + len(nl)
add = ('- 🎬 12/20 まとめ2本（tmp/x1216/vid/shots1220.md・字幕 mk_chunks1220.py・道具 tmp/video/mk_render1220.py＝stage_book1220／stage_choir1220・試し trial1220.py）▶ お笑い＝飛び出す絵本12ページ（owarai_1220_01〜12 そろった・11と12に oshinavi.jp）＋暖炉の部屋 bg_book.mp4 ▶ J-POP＝聖歌隊6コマ（choir_1220_1b・2〜6・もやなし）＋礼拝堂 chapel.mp4（窓が服の5色とかぶった＝月明かりの淡い色に描き直し）▶ 止め絵の試しは2本とも動いた・字幕の行 お笑い19・J-POP 10（歌に出る NMB48 を足した）▶ J-POP の試し動画を裏で → お笑い → 確認ページ → すちこ' + nl +
       '- 🌞 08:1x 平日の昼の鎖 tmp/x1216/day_chain16.py（mk_day16.py で 12/14 から写した・CoRich → 県 → こくちーず → TIGET/チケボ/チケットペイ/松竹/宝塚 → FANY → TicketDive → 楽天・17:00 で止める）＝夜通しの鎖（e+ の段）が「おわり」になってから動く ▶ 見張り 67934883（5分おき・今日だけ）' + nl)
assert '🌞 08:1x 平日の昼の鎖' not in s
s = s[:j] + add + s[j:]
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'add', 'plan.md', 'tmp/x1216/plan_add_am.py', 'tmp/x1216/commit_plan_am.py'])
r = subprocess.run(['git', 'commit', '-m', '12/16 朝（commit だけ）：12/20 まとめ2本の進み具合と平日の昼の鎖を plan.md に\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48CYgoEib4nVsHs2q5'], capture_output=True, text=True, encoding='utf-8', errors='replace')
print(r.returncode, r.stdout[-200:])
