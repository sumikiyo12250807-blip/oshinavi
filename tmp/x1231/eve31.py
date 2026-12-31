# 17時発売の締切・見回り表に7組・画面の番人・記録
import io, json, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
def go(a):
    q = subprocess.run(a, capture_output=True, text=True, encoding='utf-8', errors='replace'); print(a[-2:], q.returncode, q.stdout[-420:], q.stderr[-300:]); return q
PY = [sys.executable, '-X', 'utf8']
assert go(PY + ['tmp/x1231/td_n31.py', '--apply']).returncode == 0
P = '.claude/state/fc_watchlist.json'; W = json.load(io.open(P, encoding='utf-8'))
S = [('チェ・ジニョク', '載せた 74518', 'https://fc.jinhyukchoi.jp/news/20261212/'), ('FEST VAINQUEUR', '載せた 74519', 'https://fest-fc.fanpla.jp/news/detail/101015'),
     ('T-SQUARE', '載せた 74520・74522', 'https://www.tsquare.jp/news/detail/100589'), ('宇野結也', '載せた 74521', 'https://unoyuya-official.bitfan.id/contents/481248'),
     ('Hi-Fi Un!corn', '載せた 74523', 'https://www.hifiunicorn.com/post/news_463'), ('中森明菜', '電子チケットがローチケ＝載せてよいか夜に聞く', ''), ('NICOLE', '電子チケットがローチケ＝載せてよいか夜に聞く', '')]
for k, r, u in S:
    o = W.get(k, {'artist': k, 'first': '2026-12-31', 'url': ''}); o.update(checked='2026-12-31', result=r, url=u or o.get('url', '')); W[k] = o
io.open(P + '.new', 'w', encoding='utf-8').write(json.dumps(W, ensure_ascii=False, indent=1, sort_keys=True)); os.replace(P + '.new', P); print('見回り表', len(W))
assert go(['node', 'tools/gate_badge_render.js']).returncode == 0
p = 'plan.md'; t = io.open(p, encoding='utf-8', newline='').read(); k = t.index('\n') + 1; nl = '\r\n' if t[k-2] == '\r' else '\n'
io.open(p, 'w', encoding='utf-8', newline='').write(t[:k] + nl.join(['- 🎬 ✅ 12/31 夕 1/4 お笑い「みんな大吉の初詣」の試し動画を送った（tmp/video/matome0104o/trial.mp4）▶ お笑い・J-POP の2本とも すちこの OK 待ち → full_0104.py o／p', '- 🎫 ✅ 12/31 夕 17:00 発売の 74570 の締切・おっちゃんの7組をファンクラブの見回り表に足した']) + nl + t[k:])
io.open('tmp/x1231/msg_eve.txt', 'w', encoding='utf-8').write('12/31（commit だけ・夜の push で公開）：17:00 発売の 74570 の締切・ファンクラブの見回り表に7組・1/4 お笑いの試し動画\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
assert go(PY + ['tmp/x1112/commit.py', 'tmp/x1231/msg_eve.txt', 'plan.md', P, 'tmp/x1231/eve31.py']).returncode == 0
go(['git', 'log', '-1', '--format=%h %s'])
