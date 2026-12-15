# 12/15 ラジオの筋書きを作り直し（奇想天外に）＝今の絵のうち 01・02・05・12 を新しい並びの 01・02・03・12 に写す
import shutil
D = 'C:/Users/user/Downloads/'
for a, b in ((1, 1), (2, 2), (5, 3), (12, 12)):
    shutil.copy(D + 'radio_1219_%02d.png' % a, D + 'radio2_1219_%02d.png' % b)
print('ok')
