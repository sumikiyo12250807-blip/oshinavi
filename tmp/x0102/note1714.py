# 昼の便の残りを plan.md に書く（1回だけ）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('- 🐦'); L = '- 🌙 1/2 17:13 昼の便は 17:00 の決まりで予定どおり止まった（壊れた物なし・鍵なし・未保存なし）。**残り＝20:17 の支度で 0:30 からの夜通しに入れる**：① `tools/fix_eplus_fails.py tmp/x0102/noon0102_rec_eplus.txt --apply`（鍵の中→compact→画面の番人→commit）② `tools/gate_eplus_tour_shows.py --third` ③ ぴあの取りこぼし heal --ids 29100,36105,55864,66969,69931（logs/pia_sweep_2027-01-02.md・9126 は 2019年の日付＝読み違いらしい・手で見る）と pia_soldout_sweep の今日の組の残り（--resume）'
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s[:i] + L + nl + s[i:])
io.open('tmp/x0102/msg1714.txt', 'w', encoding='utf-8').write('1/2（commit だけ）：昼の便の残りの控え\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4AC7wJMgs7gQgF25GE\n')
