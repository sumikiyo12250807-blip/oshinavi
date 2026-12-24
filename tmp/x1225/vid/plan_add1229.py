# -*- coding: utf-8 -*-
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
D = 'tmp/x1225/vid/'
for f in ('suno_owarai_1229.txt', 'suno_jpop_1229.txt', 'suno_owarai_1229j.txt', 'suno_jpop_1229j.txt'):
    assert os.path.getsize(D + f) > 200, f
p = io.open('plan.md', encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in p else '\n'
L = p.split(nl)
i = next(k for k, x in enumerate(L) if x.startswith('- 🌅 05:2x 見回り'))
assert '12/29(火)発売まとめ2本' not in p
L[i:i] = [
 '- 🎵📌 **いまの歌詞＝12/29(火)発売まとめ2本** tmp/x1225/vid/suno_owarai_1229j.txt・suno_jpop_1229j.txt ▶ 行 show_rows1229.txt ▶ お笑い 5行7組（10時＝金属バット 大阪・三遊亭兼好・大王と空前メテオ・ミカボとめぞん 東京／19時＝ミックストマトジュース 東京）／J-POP・アイドル 5組（ザ・クロマニヨンズ 新潟 先行 11時・NMB48 大阪 先行 12時・Appare! 東京 19時・スプスラッシュ 東京 20時・Darli\'a 愛知 22:30）▶ 読み readings_check1229.md（空前メテオ＝くうまえめてお。外した＝PSYCHOデリック 未確認・のんふぃく！とタワー 読みの出典なし。スプスラッシュは出典なし＝かなの字のまま読んだ）▶ 登録と突き合わせ 食い違い0（lyrics1229_check.txt）・お話の行は最初から2行入り ▶ 案のページ https://claude.ai/artifact/MN3SUAW5WbriuWF8WKTShc （お笑い「こたつの海」毛糸と刺しゅうふう／J-POP「忘れもの駅の、歌う小鳥」木版画ふう・8場面×3枚）＝❓すちこの OK 待ち → 曲（ジャンルの候補＝お笑い ファンク 男性／J-POP アイリッシュ 女性）→ 絵 ▶ 🚨 Suno のダウンロード残り4（12/28 に戻る）',
 '- 🔧 ✅05:2x 65682（Zepp DiverCity＝東京）・70722（SOUND SPACE DIVA＝愛知）の県が抜けていたのを会場の公式の住所で確かめて入れた／🔎 昼に：67571 ツヅリカ 名古屋編（SOUND SPACE DEEP）も県が空＝会場の住所を確かめて入れる ▶ ✅ Bリーグ 46試合は売り場と 46件一致・commit 済み（71809〜71854・新着 1274）',
]
io.open('plan.md', 'w', encoding='utf-8', newline='').write(nl.join(L))
M = D + 'msg_lyrics1229.txt'
io.open(M, 'w', encoding='utf-8').write(
 '12/25 朝（commit だけ）：12/29 発売のまとめ2本の歌詞と案・県が抜けていた2件（65682 東京・70722 愛知）を会場の住所で確かめて入れた・plan.md\n\n'
 'Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm48TfmoLC61DQ2VUVkg\n')
fs = [D + f for f in os.listdir(D) if f.endswith(('.py', '.txt', '.json', '.md', '.html')) and '1229' in f] + [D + 'readings.json']
r = subprocess.run([sys.executable, 'tmp/x1112/commit.py', M] + fs)
print(r.returncode); print(io.open('tmp/x1112/commit.txt', encoding='utf-8').read())
print(subprocess.run(['git', 'show', '--stat', '--format=%h %ad', 'HEAD'], capture_output=True, text=True, encoding='utf-8').stdout[-900:])
