# カードのボタンを写しで動かして確かめる（きのうの test_card.py の場所と言葉だけ替える）
import io, os, re
os.chdir('C:/Users/user/oshinavi')
s = io.open('tmp/x0101/council/test_card.py', encoding='utf-8').read()
s = s.replace('C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/site2/', 'C:/Users/user/AppData/Local/Temp/claude/s/325036376371/scratchpad/site2/')
s = s.replace("['水谷豊','黒夢','空を横切る','モーツァルト!','RUFFHOUSE']", "['ジャルジャル','HUGPRO','M-1グランプリ','氷川きよし','サンリオピューロランド','山里亮太']").replace("'50', '36386'", "'50', '36386', '24096'")
io.open('tmp/x0102/my_test_run.py', 'w', encoding='utf-8').write(s)
exec(compile(s, 'my_test_run', 'exec'))
