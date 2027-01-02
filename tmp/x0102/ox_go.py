# 公式 X 調べの名前を今日の日付で出す（きのうまでの ox_list.py の写し・読むだけ＋表を書く）
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x1207/ox_list.py', encoding='utf-8').read().replace('tmp/x1207', 'tmp/x0102').replace('date(2026, 12, 7)', 'date(2027, 1, 2)').replace('rows[:40]', 'rows[:260]')
io.open('tmp/x0102/ox_list.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'ox_list', 'exec'))
