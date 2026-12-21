# -*- coding: utf-8 -*-
# 写した朝の道具の commit の文の終わり（セッションのリンク）を今のものに替える
import io, glob
for f in glob.glob('C:/Users/user/oshinavi/tmp/x1221/*.py'):
    s = io.open(f, encoding='utf-8').read()
    if 'session_01FQDm48iBQVMjMGHZ7aWJj4' in s:
        io.open(f, 'w', encoding='utf-8').write(s.replace('session_01FQDm48iBQVMjMGHZ7aWJj4', 'session_01FQDm48iBQVMjMGHZ7aWJj4'))
        print('直した', f)
