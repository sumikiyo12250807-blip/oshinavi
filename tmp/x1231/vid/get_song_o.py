# 1/4 お笑いの本物の曲（a8b3752b・すちこ 12/31 夕「ダウンロードして」）を入れる＝get_song_p.py の写し
import io
s = io.open('C:/Users/user/oshinavi/tmp/x1231/vid/get_song_p.py', encoding='utf-8').read()
for a, b in (('matome0104p/', 'matome0104o/'), ('url_p.txt', 'url_o.txt'), ("'--left', '51'", "'--left', '50'")):
    assert a in s, a; s = s.replace(a, b)
exec(compile(s, 'get_song_o', 'exec'))
