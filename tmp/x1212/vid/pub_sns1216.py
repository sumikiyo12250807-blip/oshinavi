# -*- coding: utf-8 -*-
# sns_1216.html の頭に DOCTYPE・viewport・search を足して公開用の index.html にする（pub_sns1214.py の写し）
import io, os
X = 'C:/Users/user/oshinavi/tmp/x1212/vid/'
s = io.open(X + 'sns_1216.html', encoding='utf-8').read()
if not s.lstrip().lower().startswith('<!doctype'):
    s = '<!DOCTYPE html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' + s
s = s.replace('</title>', '</title><meta name="claude:search" content="12月15日発売のチケットのまとめ動画2本（お笑い・落語、J-POP・アイドル）に付ける TikTok・YouTube ショート・インスタの説明文とタイトルのページ。文ごとにコピーのボタンがあり、押すと写せる。表紙の画像も並ぶ。">', 1)
assert '12/15' in s and 'コピー' in s and '12/14' not in s and 'data:image/jpeg' in s
os.makedirs(X + 'sns1216pub', exist_ok=True)
io.open(X + 'sns1216pub/index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
