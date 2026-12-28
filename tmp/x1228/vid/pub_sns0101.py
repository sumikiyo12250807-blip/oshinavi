# -*- coding: utf-8 -*-
# sns_0101.html の頭に DOCTYPE・viewport・search を足して公開用の index.html にする（pub_sns1221.py の写し）
import io, os
X = 'C:/Users/user/oshinavi/tmp/x1228/vid/'
s = io.open(X + 'sns_0101.html', encoding='utf-8').read()
if not s.lstrip().lower().startswith('<!doctype'):
    s = '<!DOCTYPE html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' + s
s = s.replace('</title>', '</title><meta name="claude:search" content="1月1日発売のチケットのまとめ動画2本（お笑い、J-POP・アイドル）に付ける TikTok・YouTube ショート・インスタの説明文とタイトルのページ。文ごとにコピーのボタンがあり、押すと写せる。表紙の画像も並ぶ。">', 1)
assert '1/1' in s and 'コピー' in s and '12/31' not in s and 'data:image/jpeg' in s
os.makedirs(X + 'sns0101pub', exist_ok=True)
io.open(X + 'sns0101pub/index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
