# 絵の切り替わりの直後（重なりが残る瞬間と終わったあと）の秒を出して止め絵を作る：python xf_look.py o|p
import re, subprocess, sys
K = sys.argv[1]
s = open('C:/Users/user/oshinavi/tmp/video/render0101%s.py' % K, encoding='utf-8').read()
i = s.find('SCs'); print(s[i - 200:i + 1500])
