# パソコンに入っている読みの辞書（pykakasi）の中を見る（読むだけ）
import sys, os, pickle
sys.stdout.reconfigure(encoding='utf-8')
import pykakasi
D = os.path.join(os.path.dirname(pykakasi.__file__), 'data')
for f in os.listdir(D): print(f, os.path.getsize(os.path.join(D, f)))
from pykakasi.kanji import JConv
import inspect, pykakasi.kanji as K
print(inspect.getsource(K)[:5000])
