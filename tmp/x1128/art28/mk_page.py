# -*- coding: utf-8 -*-
# 11/28 記事3本の確認ページ（本文＋出典URL）→ artcheck_1128.html（x1119/art19/mk_page.py の形）
import io
A = 'C:/Users/user/oshinavi/tmp/x1128/art28/'
s = io.open('C:/Users/user/oshinavi/tmp/x1119/art19/mk_page.py', encoding='utf-8').read()
s = s.replace("A = 'C:/Users/user/oshinavi/tmp/x1119/art19/'", "A = '%s'" % A)
s = s.replace("ARTS = [('daibakushow', 'DAIBAKUSHOW 2026'), ('asagaya', '阿佐ヶ谷姉妹 ミーツ オーケストラ'), ('plastictree', 'Plastic Tree 年末公演')]",
              "ARTS = [('stardustrevue', 'スターダスト☆レビュー 45周年ツアー「星屑冒険王」'), ('kotobuki_kabuki', '壽 初春歌舞伎特別公演（新歌舞伎座）'), ('omanzai', '銀シャリ×ミキ ツーマンライブ「おまんざい」')]")
a = s.index('NOTES = ['); b = s.index(']\n', a) + 2
s = s[:a] + '''NOTES = [
    '独立の確かめ（別の係が、書いた係の材料を見ずに公式・売り場を自分で開き直した）＝🔴0・🟠1・🟡5 → 直したわ。「」の引用は3本とも全部ページの文字と一致・曜日も全部一致',
    'おまんざい：4月の記事が伝えたのは「5/16(土)の回」の開催決定＝4人の言葉はその回に向けたもの、と分かるように書き直した（8/30・1/22 と取り違えないように）',
    'スタレビ：インタビューは「根本要が自分で問いかけて答えた」に直した／割引 8,300円は年齢の書き方をやめて「割引の券」に／ぴあの「プレイガイド最速先行」（11/29 23:59 まで受付中）を足した／宮城（3/25 多賀城）の一般発売 R9年 1/23(土) 10:00 を足した',
    '歌舞伎：直すところ無し（早替り・壱太郎と鴈治郎の言葉は歌舞伎美人の記事で裏が取れた）',
    '登録の直しどころ（記事とは別）：歌舞伎の FANY から入った30枚がジャンル「お笑い」・出演者の欄に演目名＝お疲れ様で聞くわ',
]
''' + s[b:]
s = s.replace('<h1>11/19 の記事3本（11/21・11/22 発売の組）</h1>', '<h1>11/28 の記事3本（11/29・11/30 発売の組）</h1>').replace('artcheck_1119.html', 'artcheck_1128.html')
assert 'artcheck_1128.html' in s and 'stardustrevue' in s and '11/28 の記事3本' in s
exec(compile(s, 'mk', 'exec'))
