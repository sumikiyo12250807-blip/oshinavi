# art01 の中の、取ってきたページの写し（raw_*.txt・raw_*.txt.html）だけを消す（メールアドレスが入るため）
import glob, os
F = glob.glob('C:/Users/user/oshinavi/tmp/x0101/art01/raw_*.txt') + glob.glob('C:/Users/user/oshinavi/tmp/x0101/art01/raw_*.txt.html')
for f in F: os.remove(f)
print('消した', len(F), '残り', sorted(os.listdir('C:/Users/user/oshinavi/tmp/x0101/art01')))
