# -*- coding: utf-8 -*-
"""カードの文字に残った半角カナ（ｱ〜ﾝ・ﾞﾟ・｢｣・･・ｰ）を全角に直す。2026-11-30 新設。

  python tools/fix_halfwidth_kana.py           … 数えるだけ（exit 0＝無い／1＝ある）
  python tools/fix_halfwidth_kana.py --apply   … 書く（鍵は呼ぶ側が持つ＝prepush の中で呼ぶ）

## なぜ要るか（2026-11-30 夜 12/4 のまとめ動画の流れる字幕で 57155 千原ジュニアの「ｽｰﾊﾟｰVIP席●FANY IDﾌﾟﾚﾐｱﾑﾒﾝﾊﾞｰ」を見つけた）
- FANY・TIGET・ZAIKO などの売り場は、受付名・公演名・会場名に半角カナをそのまま返すことがある。楽天の組み立て（build_rakuten_entries）だけが
  全角に直していた＝ほかの売り場の分が 183件残っていた（ﾗﾌｫｰﾚ原宿・銀ｼｬﾘふぁん倶楽部・｢…｣ など）
- 画面で読みにくい・検索で全角の名前に当たらない・X に貼ると「文字制限を超えています」で止まる（11/6 の半角カナの罠）
- 毎朝のヒールで受付名が売り場の字で作り直される＝一度直しても戻る → **push の前に毎回この道具を通す**（tmp/x1121/prepush.py）

## 決まり
- 半角カナの**連続だけ**を NFKC で全角にする（build_rakuten_entries._half_kana と同じ形）。英数字・記号・全角の文字は触らない
- 見る欄＝name・artist・venue・dateLabel・tickets[].type
"""
import io, re, sys, unicodedata
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C

ROOT = 'C:/Users/user/oshinavi/'
HALF = re.compile(r'[｡-ﾟ]+')
FIELDS = ('name', 'artist', 'venue', 'dateLabel')


ASCII_DASH = re.compile(r'(?<=[A-Za-z0-9])ｰ(?=[A-Za-z0-9])')   # 「ONEｰMAN」の ｰ は伸ばす棒でなくハイフン＝「ONE-MAN」


def fix(s):
    s = ASCII_DASH.sub('-', s)
    return HALF.sub(lambda m: unicodedata.normalize('NFKC', m.group(0)), s)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    apply = '--apply' in sys.argv
    text = io.open(ROOT + 'index.html', encoding='utf-8', newline='').read()
    E = C.load(text)
    n, ids, ex = 0, set(), []
    for e in E:
        for k in FIELDS:
            v = e.get(k)
            if isinstance(v, str) and HALF.search(v):
                n += 1; ids.add(e['id'])
                if len(ex) < 8:
                    ex.append('id%s %s: %s → %s' % (e['id'], k, v[:40], fix(v)[:40]))
                if apply:
                    e[k] = fix(v)
        for t in e.get('tickets') or []:
            v = t.get('type')
            if isinstance(v, str) and HALF.search(v):
                n += 1; ids.add(e['id'])
                if len(ex) < 8:
                    ex.append('id%s 枠: %s → %s' % (e['id'], v[:40], fix(v)[:40]))
                if apply:
                    t['type'] = fix(v)
    print('fix_halfwidth_kana: 半角カナの欄 %d（%d件）' % (n, len(ids)) + (' → 書いた' if apply and n else ''))
    for x in ex:
        print('  ' + x)
    if apply and n:
        s0, end, _ = C.locate(text)
        text = text[:s0] + C.dump(E, True, '\r\n') + text[end:]
        io.open(ROOT + 'index.html', 'w', encoding='utf-8', newline='').write(text)
    sys.exit(1 if (n and not apply) else 0)


if __name__ == '__main__':
    main()
