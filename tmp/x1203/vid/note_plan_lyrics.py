# -*- coding: utf-8 -*-
import io, os
os.chdir('C:/Users/user/oshinavi')
s = io.open('plan.md', encoding='utf-8').read()
a = s.index('- 🎵📌 いまの歌詞（「歌詞出して」と言われたらこのリンクをすぐ出す）＝12/6(日)')
b = s.index('https://claude.ai/artifact/X3SWdx1YJs6HztL8kPX5Em', a) + len('https://claude.ai/artifact/X3SWdx1YJs6HztL8kPX5Em')
s = s[:a] + ('- 🎵📌 いまの歌詞（「歌詞出して」と言われたらこのリンクをすぐ出す）＝12/7(月)発売まとめ2本（① お笑いと落語 5組 ② J-POP 6組）＝登録と機械で突き合わせ 食い違い0（アキとケン＝おおさか ほか に直した）・読みは係が出典で（桂八十助は確かめられず外した）（tmp/x1203/vid/lyrics1207.py）\n'
             'https://claude.ai/artifact/YKxE1tL4k6kHFEZzyWHt9i\n'
             '  ▶ 気づき：55840 Baby Boo と 51178 ベイビーブー＝同じ 神奈川 R9年 4/9 公演が2枚（別の売り場）＝同じカードのまとめで見る') + s[b:]
io.open('plan.md', 'w', encoding='utf-8').write(s)
print('ok')
