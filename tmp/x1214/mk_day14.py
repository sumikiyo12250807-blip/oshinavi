# -*- coding: utf-8 -*-
# 12/14 すちこ「件数が減ってきてるから、昼間も引き続き迷惑にならない程度で収集しといて」
#  ＝夜通しの段を昼用に写す（置き場は tmp/x1214/day/・commit の文は「12/14 昼」・朝6:10止め/0:30待ちを外す）
import io, os, re
os.chdir('C:/Users/user/oshinavi')
S, D = 'tmp/x1213/', 'tmp/x1214/day/'
os.makedirs(D, exist_ok=True)


def cp(src, dst, reps):
    s = io.open(src, encoding='utf-8').read()
    for a, b in reps:
        assert a in s, (src, a)
        s = s.replace(a, b)
    s = s.replace('12/13 夜通し', '12/14 昼の収集').replace('12/14 夜通し', '12/14 昼の収集')
    io.open(D + dst, 'w', encoding='utf-8').write(s)
    print('ok', dst)


# 新しい売り場（TIGET・チケボ・チケットペイ・松竹・宝塚）＝B.LEAGUE は今朝読み直したので外す
cp(S + 'ov_night13.py', 'ov_day14.py', [("D = 'tmp/x1213/ov_n/'", "D = 'tmp/x1214/day/ov/'"), ("b'ov_night13'", "b'ov_day14'")])
# FANY の新しい公演
cp(S + 'night_fany13.py', 'fany_day14.py', [("D = 'tmp/x1213/'", "D = 'tmp/x1214/day/'"), ("SRC = 'tmp/fany_1213n.json'", "SRC = 'tmp/fany_1214d.json'"),
                                            ("night_fany13.txt", "fany_day14.txt"), ("b'night_fany03'", "b'fany_day14'")])
# CoRich（昨夜の鎖で止められて入らなかった分）
cp(S + 'corich13.py', 'corich_day14.py', [("D = 'tmp/x1213/corich_n/'", "D = 'tmp/x1214/day/corich/'")])
# 楽天・こくちーず＝朝6:10の締めと 0:30 待ちを外し、動き出してから 5時間で締める
cp(S + 'night_extra13.py', 'extra_day14.py', [
    ("DEADLINE = _now.replace(hour=6, minute=10, second=0, microsecond=0)\nif _now.hour >= 12:\n    DEADLINE += datetime.timedelta(days=1)",
     "DEADLINE = _now + datetime.timedelta(hours=5)   # 🆕12/14 昼の収集＝5時間で締める"),
    ("if not DRY and (_now.hour >= 12 or (_now.hour == 0 and _now.minute < 30)):", "if False:   # 🆕12/14 昼は 0:30 を待たない")])
# TicketDive（いちばん増える売り場）
td = io.open(S + 'night_word30/td_night.py', encoding='utf-8').read()
io.open(D + 'td_day14.py', 'w', encoding='utf-8').write(td.replace('12/14 夜通し', '12/14 昼の収集'))
print('ok td_day14.py')
s = io.open(D + 'extra_day14.py', encoding='utf-8').read()
print('extra の置き場', sorted(set(re.findall(r"tmp/x1213[^'\"]*", s)))[:8])
