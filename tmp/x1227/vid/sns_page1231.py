# -*- coding: utf-8 -*-
# 12/4 発売のまとめ2本：TikTok の説明文＋YouTube ショートのタイトル・説明文を1枚のコピーボタン付きページに → sns_1204.html
#   中身は tiktok_1204.txt（独立FC済み）だけから作る。YouTube の説明文＝TikTok の説明文と同じ（memory project_youtube_shorts_same_videos）
import io, html
X = 'C:/Users/user/oshinavi/tmp/x1227/vid/'
raw = io.open(X + 'sns_1231.txt', encoding='utf-8').read()
# 🆕12/17 すちこ「SNSの＃に#oshinaviも毎回入れてほしい」＝# だけの行（TikTok・YouTube 説明文・インスタ）の頭に #oshinavi を足す（YouTube タイトルは下で最後に足す）
raw = '\n'.join(('#oshinavi ' + l) if l.startswith('#') and '#oshinavi' not in l.lower() else l for l in raw.split('\n'))
assert raw.count('#oshinavi ') == sum(1 for l in raw.split('\n') if l.startswith('#')), '#oshinavi の足し忘れ'
note = io.open(X + 'sns_note1231.txt', encoding='utf-8').read().strip()
blocks = [b for b in raw.split('===== ') if b.strip()]
secs = []
for i, b in enumerate(blocks):
    lines = b.strip('\n').split('\n')
    title = lines[0].strip()
    fn = lines[1].strip()
    yt = [l for l in lines if l.startswith('YouTube タイトル：')]
    assert len(yt) == 1, title
    ytt = yt[0].split('：', 1)[1]
    # 🆕12/17 すちこ「タイトルに毎回入れてるよ　１００文字以内に収まってるわ」＝タイトルの最後にも #oshinavi
    if '#oshinavi' not in ytt.lower():
        ytt = ytt + ' #oshinavi'
    assert len(ytt) <= 100, ('YouTube のタイトルが100字を超える', len(ytt))
    assert 2 <= ytt.count('#') <= 6 and ytt.endswith('#oshinavi'), ('タグが名前＋#oshinavi でない', ytt)
    ig_i = lines.index('Instagram：')
    ig = '\n'.join(lines[ig_i + 1:]).strip()
    assert ig and len(ig) <= 2200
    desc = '\n'.join(l for l in lines[2:ig_i] if not l.startswith('YouTube '))
    # 🆕11/29夜 すちこ「タイトルと＃が100文字まで」（説明文の100字は取り違え）＝説明文は TikTok の文のまま・タイトルは別の文＋名前の # で100字以内
    _ls = desc.split('\n'); _k = [j for j, l in enumerate(_ls) if 'oshinavi.jp' in l][0]
    ytd = '\n'.join([_ls[0], _ls.pop(_k)] + _ls[1:]) if _k > 1 else desc
    def box(lbl, txt, k):
        return ('<div class="box"><div class="lbl">%s <button onclick="cp(\'%s\',this)">コピー</button></div>'
                '<pre id="%s">%s</pre></div>') % (lbl, k, k, html.escape(txt))
    import base64, os
    tp = 'C:/Users/user/Downloads/' + fn.replace('_matome.mp4', '_thumb.jpg')
    thumb = ''
    if os.path.exists(tp):
        thumb = '<figure class="th"><img src="data:image/jpeg;base64,%s" alt="サムネイル"><figcaption>サムネイル（仮）：Downloads\\%s</figcaption></figure>' % (
            base64.b64encode(open(tp, 'rb').read()).decode(), os.path.basename(tp))
    secs.append('<section><h2>%s</h2><p class="fn">動画：Downloads\\%s（まだありません・できたらこの名前）</p>%s%s%s%s</section>' % (
        html.escape(title), html.escape(fn), thumb,
        box('TikTok 説明文', desc, 't%d' % i), box('YouTube タイトル（# まで入れて %d字）' % len(ytt), ytt, 'y%d' % i), box('YouTube 説明文（2行目に oshinavi.jp を上げた版）', ytd, 'd%d' % i) + box('Instagram（リール）の文 %d字' % len(ig), ig, 'g%d' % i)))
page = '''<title>12/31 SNS の文</title><meta name="claude:viewport-fit-sides" content="cover"><style>
:root{--bg:#f7f5f8;--fg:#1f1a22;--sub:#5f5468;--card:#fff;--line:#e5dde9;--acc:#b0306a}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#141116;--fg:#f4eff6;--sub:#b9aac2;--card:#201b24;--line:#372f3d;--acc:#ff7fb0;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#141116;--fg:#f4eff6;--sub:#b9aac2;--card:#201b24;--line:#372f3d;--acc:#ff7fb0;color-scheme:dark}
body{background:var(--bg);color:var(--fg);font-family:system-ui,"Hiragino Sans","Meiryo",sans-serif;line-height:1.7;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:16px}
main{max-width:760px;margin:0 auto}h1{font-size:1.15rem;text-wrap:balance}h2{font-size:1.02rem;margin-top:26px;color:var(--acc)}p{color:var(--sub)}.fn{font-size:.9rem;word-break:break-all}
.box{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px;margin:10px 0}.lbl{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:.92rem;margin-bottom:6px}
pre{white-space:pre-wrap;word-break:break-word;margin:0;font-family:inherit;font-size:.95rem}button{font:inherit;padding:6px 14px;border-radius:999px;border:1px solid var(--acc);background:transparent;color:var(--acc)}
ul{color:var(--sub);padding-left:1.2em}.th{margin:10px auto;max-width:320px}.th img{width:100%;height:auto;border-radius:10px;display:block}.th figcaption{font-size:.85rem;color:var(--sub);word-break:break-all}
</style><main><h1>12/31 発売のまとめ2本 TikTok・YouTube ショート・インスタの文</h1><p>@@NOTE@@</p>
<ul><li>TikTok：「コンテンツの開示 → あなたのブランド」だけにチェック＋「AI生成」ラベルをオン</li>
<li>Instagram：リールで上げる・文は TikTok と同じ確かめ済みの事実だけ（oshinavi.jp はプロフィールのリンクに）</li>
<li>YouTube：子ども向けではない／有料プロモーションはチェックしない／改変・合成コンテンツ（AI の使用）は「はい」も「いいえ」も選ばない</li></ul>
@@SECS@@</main><script>
function cp(id,b){const t=document.getElementById(id).innerText;const done=()=>{b.textContent='コピーした';setTimeout(()=>b.textContent='コピー',1500)};
try{navigator.clipboard.writeText(t).then(done).catch(()=>sel(id))}catch(e){sel(id)}}
function sel(id){const r=document.createRange();r.selectNodeContents(document.getElementById(id));const s=getSelection();s.removeAllRanges();s.addRange(r)}
</script>'''.replace('@@NOTE@@', html.escape(note)).replace('@@SECS@@', ''.join(secs))
io.open(X + 'sns_1231.html', 'w', encoding='utf-8').write(page)
print('ok')
