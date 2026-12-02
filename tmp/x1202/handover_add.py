# -*- coding: utf-8 -*-
# 12/2 19時 すちこ「今夜電源切ってリフレッシュ…ひと段落したらクリアするから引継ぎ書いて」＝plan.md の 12/2 の頭に引き継ぎを入れる
import io
p = 'C:/Users/user/oshinavi/plan.md'
s = io.open(p, encoding='utf-8', newline='').read()
NL = '\r\n' if '\r\n' in s[:300] else '\n'
s = s.lstrip('﻿')
head = '# ▶▶ 12/2(水)（道具は tmp/x1202）' + NL
assert s.startswith(head), ascii(s[:60])
H = '''## 🧳 引き継ぎ（12/2 19:0x・すちこが /clear と電源を切ってリフレッシュ）
- 再開の合図＝「夜の便やって」（22:07 の夜の便から）／朝は「おはよう」
- ①状態：未公開の commit **22本**（origin/main..HEAD）＝今夜の夜の push で全部出す・カード 約19,269（504組まとめたあと）
  - 🔄 裏で回っていた昼の便 tmp/x1202/noon02.py＝e+ のツアーの抜けの番人 gate_eplus_tour_shows --third（17:21〜）→ ぴあの見直し（今日の組）が**途中**。電源を切ると止まる＝鍵 tmp/x1112/index.lock が残っていたら中身を見てから外す・index.html の差分を git で確かめる（見直しは index を書く前なら差分なし）。続きは夜の便で noon02.py の 119 行目から（ツアーの番人 → 見直し）を回し直す
  - 🔄 係2人が作っていた道具（index.html は触らない約束）＝CoRich tools/corich_harvest.py・build_corich_entries.py（試し tmp/x1202/collect/corich_try.json・corich_report.md）／こくちーずプロ tools/kokuchpro_harvest.py・build_kokuchpro_entries.py（kokuchpro_report.md）。途中で切れたらファイルの有無を見て作り直し（memory project_kokuchpro_corich_ok）
- ②次にやること：
  - 22:07 夜の便＝今日発売のいちばん遅い 22:00 のあと（tmp/x1201/today_times1202.txt）・ヒール → prepush（tmp/x1121/prepush.py＝同じカードのまとめ・ジャンルの言葉・番人）→ **夜の push** → 夜通しの収集
  - 20:03 Gmail の見回り（memory project_gmail_patrol_nightly）・20:47 TikTok＋YouTube の声かけ（12/5 のまとめ2本）＝切っていたら次に開いた時にすちこに聞く
  - 🚨 アラームは /clear で全部消える＝入れ直す：12/3 10:37 音楽ニュースからファンクラブ先行（木曜）・12/5 11:17 STARTO のファンクラブ先行の見直し（SixTONES「12月上旬にご案内」）・12/7 10:37 ファンクラブの見回り（月曜）・12/3 朝の便の一日のアラーム一式
  - CoRich・こくちーずの道具ができたら 2.5次元協会（週1の名簿の点検）とステージナタリー（Atom で気づく）の道具 → 夜通しの収集に入れる（ぴあ以外＝番人を通してから振り分け）
  - 12/4 お笑い YouTube の回数を見る（12/2 は1回）・12/9 X のフォロワーの週を比べる・12/5 山里亮太の140 宮城の e+ 一般をもう一度見る
- ③すちこの返事待ち：
  - 📰 記事3本（天童よしみ・中村佳穂・山里亮太の140）の「記事OK」＝確認ページ https://claude.ai/artifact/JbX5PMDXnZ1uGQ8rzKkAaf ・OK のあと夜の push で公開（47130・41821 の watch）
  - 🔧 vendor_sweep_daily（TIGET・FANY の毎日の点検）＝今日まだ。すちこがパソコンで `! python tools/vendor_sweep_daily.py`
  - ❓お疲れ様で聞く＝下の行の荻野目・かが屋・和田唱・舟木一夫・12/1 からの持ち越し（観覧券ではない9件・Mrs. GREEN APPLE・57207 ほか）／迷う同じカード 225組
- ④済んだこと（今日）：朝の push 487fc22・期限切れ 218件・振り分け 477件・ファンクラブ 24件・怪談とジャンルの言葉 345件・同じカード 504組・抜き打ち30件（🔴2🟠9 直した）・TIGET 全件（券種C形・非公開 22件）・昼の便（今日発売・e+ 照合・隠れ枠ヒール 消えた0）・X 12/3 の5本を予約して一致を確かめた・12/6 の動画2本と説明文（https://claude.ai/artifact/6uKaUMTwME21X8m9GXbJtu ）・講演会と舞台の集め先の提案→こくちーず・CoRich・2.5次元・ナタリーは OK／Peatix は使わない
- ⑤記録：logs/removed_2026-12-02.md・logs/assigned_2026-12-02.md・tmp/x1202/spot/rootcause.md・tmp/x1202/numbers_1202.md・tmp/x1202/collect/survey.md
'''.replace('\n', NL)
s = head + H + s[len(head):]
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
