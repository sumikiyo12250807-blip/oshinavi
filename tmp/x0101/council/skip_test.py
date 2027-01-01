# 名前から外す言葉の試し（読むだけ）
import sys
sys.path.insert(0, 'tools'); sys.stdout.reconfigure(encoding='utf-8')
import json, build_artist_pages as B
print(B.SKIP_NAME.pattern[:170])
for n in ['and more...', 'AND MORE', 'GUEST', 'SPECIAL GUEST', 'Guest Coming Soon・・・', 'ほか、決まり次第更新!', 'ほかゲストあり', 'ほか村', 'SPECIAL GUESTヒューガー', 'LOST BACKGAMMON', '水谷豊']: print(n, '→', '外す' if B.SKIP_NAME.search(n) else '残す')
new = B.SKIP_NAME.pattern.split('|^ほか、?(?:決まり次第|ゲスト)|')[0]; import re
R = json.load(open('tools/artist_rest.json', encoding='utf-8')); print('外れるページ', [(k, v['name']) for k, v in R.items() if re.search(new + '|^ほか、?(?:決まり次第|ゲスト)', v['name'])])
