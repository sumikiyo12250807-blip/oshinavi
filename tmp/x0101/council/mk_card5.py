# 友だちに送る＝LINE の緑・カレンダー＝青い蛍光色（1回だけ回す）
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('js/oshi.js', [('.os-list{max-height', '.os-card .os-b.g{background:#06c755;border-color:#5dffa0;color:#fff;box-shadow:0 0 10px rgba(6,199,85,.65)}.os-card .os-b.c{background:#0a6cff;border-color:#5cc8ff;color:#fff;box-shadow:0 0 12px rgba(30,140,255,.9)}.os-list{max-height')])
W = 'すちこ「友達に送るのボタンの色はLINEの色で、カレンダーは青い蛍光色にしてみて」'
sub('plan.md', [('＝その並びに直した ▶', '＝その並びに直した ▶ ' + W + '＝色も直した ▶')])
sub('C:/Users/user/.claude/projects/C--Users-user-oshinavi/memory/project_artist_pages.md', [('ほか2つは券の下＝ホテルの上', 'ほか2つは券の下＝ホテルの上・色は' + W)])
s = io.open('tmp/x0101/council/msg_card.txt', encoding='utf-8').read(); i = s.index('\n')
io.open('tmp/x0101/council/msg_card.txt', 'w', encoding='utf-8').write('1/1 夜（commit だけ・公開は 1/2 昼の push）：カードのボタンの色＝友だちに送るは LINE の緑・カレンダーは青い蛍光色' + s[i:])
