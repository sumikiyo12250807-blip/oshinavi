# plan.md に見本と返事待ちを1行（1回だけ回す）
import io
s = io.open('C:/Users/user/oshinavi/plan.md', encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
a = '- 🐦 1/1 16:4x 今夜の X 3本'; assert s.count(a) == 1 and 'sample1.png' not in s
i = s.index(a)
s = s[:i] + '- 🔎 1/1 17時ごろ すちこの決定「人が来るようにするのが先決・お金は二の次の段階」（memory project_council_0101）▶ 名前のページの先頭に先の締切を出す見本＝tmp/x0101/council/sample1.png（水谷豊 36386・作り方 sample1.py）を送った＝❓すちこの OK 待ち → OK なら tools/build_artist_pages.py の page_html（題・説明文・先頭の行）を直して830枚・青い字は黒い背景で読みにくいので明るい色に ▶ そのあと 友だちに送る → マイ推し・カレンダー（作れると答えた・作る OK はまだ）' + nl + s[i:]
io.open('C:/Users/user/oshinavi/plan.md', 'w', encoding='utf-8', newline='').write(s); print('ok')
