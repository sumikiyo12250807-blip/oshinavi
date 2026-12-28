# -*- coding: utf-8 -*-
# 12/28 見回り：found_A・found_B を F.json にまとめ、読み直しの係に渡す URL だけの頼み書きを作る（値は見せない）
import io, json
D = 'C:/Users/user/oshinavi/tmp/x1228/fc/'
F = json.load(io.open(D + 'found_A.json', encoding='utf-8')) + json.load(io.open(D + 'found_B.json', encoding='utf-8'))
F = [t for t in F if t['artist'] != 'HACHI']
json.dump(F, io.open(D + 'F.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
urls = []
for t in F:
    if t['url'] not in urls:
        urls.append(t['url'])
L = ['# ファンクラブ先行の読み直し（12/28・係）', '',
     '報告もファイルもすべて日本語で。下の公式ページを1本ずつ開き（4秒以上あける・urllib で読めなければ WebFetch か Claude in Chrome の新しいタブ。終わったらタブを閉じる・クッキーは断る）、',
     'そのページに書いてある **ファンクラブ（会員）先行** の受付と、その受付の対象の公演を、書いてある通りに読み取ってください。推測しない（県がページに無ければ "記載なし"）。',
     '一般発売・プレイガイド先行・モバイル会員だけの受付・当たった人だけの席の抽選は読まない。', '',
     '見るページ：'] + urls + ['',
     '書くファイル：C:/Users/user/oshinavi/tmp/x1228/fc/verify_F.json ＝配列。1件の形：',
     '{"url": 見たURL, "fc": 受付名そのまま, "shows": [{"date":"YYYY-MM-DD","venue":会場名そのまま,"pref":県}], "windows": [{"start":"YYYY-MM-DD HH:MM","end":"YYYY-MM-DD HH:MM"}], "quote": 受付期間が書いてある原文（200字まで）}',
     '1つのページに受付がいくつもあり、受付ごとに対象の公演が違えば、別の件に分ける。時刻が書いていなければ "YYYY-MM-DD" だけ。R9年・2027年に注意。',
     'メールアドレスや個人の名前は書かない。Bash は1つの命令を単発で（&& ; | $( ) <<・ループは使わない）。',
     '最後の返事は「見たページ n・読み取った受付 n」だけ短く。']
io.open(D + 'prompt_verify.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(F), '件', len(urls), 'ページ')
