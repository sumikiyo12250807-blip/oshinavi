import io, json
R = 'C:/Users/user/oshinavi/'
io.open(R + 'tmp/x0101/numbers_0101.md', 'w', encoding='utf-8').write('''# 数字の日報 1/1 14:4x（画面で読んだ）

## X（7日 12/26〜1/1・1/1 は途中）
- 表示 85.1K（昨日 95.4K）・反応 74（77）・プロフィールを見た 54（62）・いいね 15（11）・リポスト 0・ブックマーク 5（4）・返信 0
- フォロワー 102（昨日 101・プロフィールでも 102）・24時間で動いた 81/102・認証済み 9
- 12/31＝日本陸上 779（19:31）／お笑い 1.6K（19:46）／音楽 1.9K（20:01）＝約19時間で計 4.3K
- 12/30＝952／1.7K／1.1K ・ 12/29＝1.8K／4.9K／1.3K ・ 12/28＝2.9K／2.6K／1.9K ・ 12/27＝7.1K／4.3K／3.8K
- 時刻の試し：19:31 始まりの3日目は 4.3K＝20時すぎ始まり（4.5K・3.1K）と変わらない＝「早いほうが多い」は弱くなった（大みそか）

## サイト（GA4・7日 12/25〜12/31）
- 訪問 524（昨日の日報 547）・ちゃんと見た 313（333）・59.73%
- 来た先：検索 278（295）・直接 149（151）・AI 70（68）・SNS 19（24）
- 見られた回数 759（776）・ticket_click 66（69）・affiliate_click 18（24）
- 12/31 の1日：38人・見られた 102回・ticket_click 8・affiliate_click 1 ／ 1/1 途中：15人・41回・どちらも 0
- 見た目を変えたあと（12/31＋1/1 途中）＝143回見られて 1回（ふだん約3%なら4回ほど）＝少なめだがまだ少なすぎて言えない。判定 1/6

## 検索（Search Console・12/24〜12/30）
- クリック 114（123）・表示 3,380（3,590）・CTR 3.4%・平均 8.5位／登録済みのページ 3.36万（12/28 時点・11/27 は 2.55万）
- 🚨 2週ずつ比べると大きく減っている：11/30〜12/13 クリック 626・表示 2.16万 → 12/16〜12/29 クリック 245・表示 7,810（平均順位は 8.1 → 8.5）
  - トップの表示 4,190 → 38 は、関係ない語（店の住所・爆サイなど）で出ていた分が消えた＝3か月で表示 3.15万・クリック 125・前から出たり消えたりの波。トップは Google に登録されたまま（URL 検査）
  - 減ったのは artist ページ（トップを除くと クリック 604 → 244）。減りの大きい10枚弱を開いた：全部 200・noindex なし。多くは「いま買える枠なし」のページ（浜田麻里・焼栗祭・Jimmy Carr・紡希さきな・人生を変えたコント）。公演が残っているのに順位が落ちたページもある（綾小路きみまろ 8.3 → 14.4位・オール阪神・巨人 2.8 → 7.6位）
  - わけは分かっていない（年末・終わった公演・順位の落ちのどれがどれだけかは未確認）

## 90日の目標（1/11）と並べると
- 検索クリック 1日約16（30日目の目標 30）・訪問 1日約75（60日目の目標 300人）・GA4 の収益 ¥0（報酬の画面は今日は見ていない）＝届いていない

## 取れていない
- TikTok・YouTube・Amazon・バリューコマース（今日は見ていない）・インスタはお休み
''')
p = R + 'tmp/x_media_log.json'; s = io.open(p, encoding='utf-8', newline='').read(); d = json.loads(s)
if d['_followers'][-1]['date'] != '2027-01-01':
    nl = '\r\n' if '\r\n' in s else '\n'; i = s.index('"_followers_note"'); j = s.rindex('}', 0, i) + 1
    s = s[:j] + ',' + nl + '  {' + nl + '   "date": "2027-01-01",' + nl + '   "count": 102,' + nl + '   "src": "プロフィール 14:4x"' + nl + '  }' + s[j:]
    d2 = json.loads(s); assert d2['_followers'][:-1] == d['_followers'] and d2['posts'] == d['posts']
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
t = R + 'tmp/tiktok/trials.md'; x = io.open(t, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in x else '\n'
if '- 1/1 X：' not in x:
    io.open(t, 'w', encoding='utf-8', newline='').write(x.rstrip() + nl + '- 1/1 X：19:31 始まりの3日目（12/31）＝約19時間で3本 4.3K＝20時すぎ始まりの日（4.5K・3.1K）と変わらない＝早い時刻のおかげとは言えなくなった。時刻は 19:31 のまま（戻す理由もない）' + nl
        + '- 1/1 サイト：検索のクリックが2週で 626 → 245。次の手＝公演が残っているのに順位が落ちた artist ページ（綾小路きみまろ・オール阪神巨人 など）を拾い出して、何が違うかを調べてから直しを1つ試す' + nl)
p = R + 'plan.md'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; h, r = s.split(nl, 1)
if '📊 ✅ 1/1' not in s:
    io.open(p, 'w', encoding='utf-8', newline='').write(h + nl + '- 📊 ✅ 1/1 日報（tmp/x0101/numbers_0101.md）＝X フォロワー 102・お金のボタン 7日 18回・🚨検索のクリックが2週で 626 → 245（減ったのは artist ページ・わけは未確認）▶ 1/2 の昼に、公演が残っているのに順位が落ちた artist ページを拾って違いを調べ、直しを1つ試す ▶ 見た目の判定は 1/6' + nl + r)
p = R + '.claude/state/alarms_20270101.txt'; a = io.open(p, encoding='utf-8', newline='').read()
if '✅済み 14:37' not in a: io.open(p, 'w', encoding='utf-8', newline='').write(a.replace('14:37 数字の日報', '✅済み 14:37 数字の日報'))
io.open(R + 'tmp/x0101/msg_num01.txt', 'w', encoding='utf-8').write('1/1（commit だけ）：数字の日報・検索のクリックが2週で減った分の下調べ\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4BSEHtavx8tWrGUMtw\n')
print('書いた', '✅済み 14:37' in io.open(p, encoding='utf-8').read())
