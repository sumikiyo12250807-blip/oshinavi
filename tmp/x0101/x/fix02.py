# 別の係の確かめのあとの直し → 指紋・予約の道具・確認ページを作り直す → plan.md に1行（1回だけ回す）
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi'); sys.stdout.reconfigure(encoding='utf-8')
X = 'tmp/x0101/x/'
def rep(f, L):
    s = io.open(X + 'post/' + f, encoding='utf-8').read()
    for a, b in L: assert s.count(a) == 1, (f, a, s.count(a)); s = s.replace(a, b)
    io.open(X + 'post/' + f, 'w', encoding='utf-8').write(s)
P = '00:00 無料ライブ パワーオブフリー／東京（予約）\n'
rep('mat01.txt', [(P, ''), ('（発売の時刻は、まだ分かっていないの）', '（発売の時刻は、まだ確かめられていないの）')])
rep('mat02.txt', [('00:00 Motto Conte', P + '00:00 Motto Conte')])
rep('mat03.txt', [('他にも30件以上あるわ', '他にも40件近くあるわ'), ('他にも10件以上あるわ', '他にも10件近くあるわ'), ('（プロジェクトに申し込んだ人の優先エリア）', '（プロジェクトに申し込んだ人の優先エリアの抽選）'), ('VALKYRIA／QUEEN RABITT／Rezaria ほか', 'VALKYRIA／Rezaria ほか')])
q = subprocess.run([sys.executable, '-X', 'utf8', X + 'wrap02.py'], capture_output=True, text=True, encoding='utf-8', errors='replace'); print(q.returncode, q.stdout[:700], q.stderr[-600:]); assert q.returncode == 0
s = io.open('plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
i = s.index('- 🐦 ✅ 12/31 夕 今夜の X 3本を予約した')
s = s[:i] + '- 🐦 1/1 16:4x 今夜の X 3本（1/2 発売）の文面＝tmp/x0101/x/post/・全文をチャットに出した ▶ すちこの OK 待ち → 予約 19:31・19:46・20:01（道具 tmp/x0101/x/js_mat0*.txt・指紋 post_hash.txt・動画の場所 mk_sched.txt）。別の係が確かめて5か所直した・ぴあと B リーグの売り場は開いていない（登録と照合）・ニュースから拾った物はなし（テレビ番組の話だけだった）' + nl + s[i:]
io.open('plan.md', 'w', encoding='utf-8', newline='').write(s)
print(io.open(X + 'all_0102.txt', encoding='utf-8').read())
