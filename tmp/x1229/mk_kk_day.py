# 夜の night_extra28 のこくちーずの段を、昼用（12:20 まで・tmp/x1229/kk_day.py）に写す＋ボタンと一緒に commit するメッセージ
import io
R = 'C:/Users/user/oshinavi/'
t = io.open(R + 'tmp/x1228/night_extra28.py', encoding='utf-8').read()
def s1(a, b):
    global t
    assert a in t, a; t = t.replace(a, b)
s1("DEADLINE = _now.replace(hour=6, minute=10, second=0, microsecond=0)\nif _now.hour >= 12:\n    DEADLINE += datetime.timedelta(days=1)\n", "DEADLINE = _now.replace(hour=12, minute=20, second=0, microsecond=0)\n")
s1("if not DRY and (_now.hour >= 12 or (_now.hour == 0 and _now.minute < 30)):", "if False:")
s1('tmp/x1228/extra_n/', 'tmp/x1229/kk_n/'); s1('tmp/x1228/night_extra28.txt', 'tmp/x1229/kk_day.txt'); s1('tmp/x1228/night_extra28.py', 'tmp/x1229/kk_day.py')
s1("if too_late('こくちーず 投入'):", "if False:")
s1('session_01FQDm48PYyMDuo3e4L16PmC', 'session_01FQDm4A3QKjwD29cH32GgWb')
s1("'12/28 夜通し（commit だけ）：こくちーず", "'12/29 昼前（commit だけ・公開は次の push）：こくちーず")
s1('06:10 を過ぎた', '12:20 を過ぎた')
compile(t, 'kk_day', 'exec'); io.open(R + 'tmp/x1229/kk_day.py', 'w', encoding='utf-8').write(t)
io.open(R + '.claude/state/kokuchpro_skip.txt', 'w').write('0\n')
io.open(R + 'tmp/x1229/msg_kkbtn.txt', 'w', encoding='utf-8').write('12/29（commit だけ・公開は昼）：画面にこくちーずのボタン（CSS・linkDefs・ネオン画像・売り場の並び・クリックの数え）＝12/2 すちこ OK の集め先なのに、ボタンが無くて入る手前で止まっていた\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01FQDm4A3QKjwD29cH32GgWb\n')
print('ok')
