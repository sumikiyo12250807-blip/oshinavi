# 夜の push の記録（1回だけ回す）
import io
p = 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; a = '- ♥ 1/1 19:3x すちこ「付けて」'; assert s.count(a) == 1 and 'ab7941e2ba5f' not in s
i = s.index(a); s = s[:i] + '- 🚀 ✅ 1/1 19:53 夜の push（今日2回目・最後・ab7941e2ba5f）＝**今日はもう push しない**。19:57 公開の最終更新 19:47 を確かめた・止める行0・18時と19時の発売分は締切が入っていた ▶ 本番で マイ推しに入れる→トップの入口→一覧→リンクで戻す・友だちに送る の画面まで動いた（パソコンの Chrome）。携帯の実機はまだ＝すちこの感想待ち' + nl + s[i:]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('tmp/x0101/council/msg9.txt', 'w', encoding='utf-8').write('1/1（commit だけ）：夜の push の記録・本番でマイ推しを確かめた\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
