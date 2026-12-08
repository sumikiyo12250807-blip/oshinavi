# -*- coding: utf-8 -*-
# render1212.py を写して render1213.py を作る（12/13 発売まとめ2本）
#   o＝お笑い（スカの曲・背景 ska.mp4＝あたしが描いた昼→夕方の海辺の野外ダンスホール）
#   p＝J-POP とアイドル（男性の声のゆったりしたディスコ・背景 disco.mp4＝あたしが描いた夜のディスコ）
#   🆕 流れる字幕は早めに（12/9 すちこ「スクロールはゆっくりじゃなく早めに」）＝1秒に MINSP px より遅くなる日は、同じ行を何周か続けて流す
#   時刻（pre_t・fin_t・toast_t・cut）は times1213.json（歌詞の聞き取りから決める）
import io, json
V = 'C:/Users/user/oshinavi/tmp/video/'
s = io.open(V + 'render1212.py', encoding='utf-8').read()
TM = json.load(io.open(V + 'times1213.json', encoding='utf-8'))
a = s.index('CFG = {')
b = s.index('}[KEY]') + len('}[KEY]')
CFG = '''CFG = {
    # o＝12/13 お笑い（song.mp3＝スカ・背景 ska.mp4＝あたしが描いた海辺の野外ダンスホール・昼→夕方）
    'o': dict(D=V + 'matome1213o/', BG='ska.mp4', chunks='chunks_1213.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=%(o_h)d, sway=1.0,
              dance=True, ska=True, pre_t=%(o_pre).2f, fin_t=%(o_fin).2f, toast_t=%(o_toast).2f, cut=%(o_cut).2f, minsp=%(o_sp)d,
              head1='12/13(日) 発売', head2='お笑い・落語', out='oshinavi_1213_owarai_matome',
              STROKE=(30, 30, 70, 255), GLOW=(255, 210, 60, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 214, 120, 255), HEAD2=(255, 255, 255, 255), bounce=0),
    # p＝12/13 J-POP とアイドル（song.mp3＝男性の声のゆったりしたディスコ・背景 disco.mp4＝あたしが描いた夜のディスコ）
    'p': dict(D=V + 'matome1213p/', BG='disco.mp4', chunks='chunks_1213.json',
              people=[('a', 1), ('a', 2), ('a', 3), ('a', 4), ('a', 5)],
              anchors={'a': 'anchor_a.json'}, nk=3, seg=8, seq=[1, 2, 3, 2], solo_h=%(p_h)d, sway=1.0,
              dance=True, disco=True, pre_t=%(p_pre).2f, fin_t=%(p_fin).2f, toast_t=%(p_toast).2f, cut=%(p_cut).2f, minsp=%(p_sp)d,
              head1='12/13(日) 発売', head2='J-POP・アイドル', out='oshinavi_1213_jpop_matome',
              STROKE=(40, 14, 70, 255), GLOW=(255, 140, 210, 255), DONE=(255, 222, 80, 255), TODO=(255, 255, 255, 255),
              TC=(255, 214, 120, 255), HEAD2=(255, 255, 255, 255), bounce=0),
}[KEY]''' % TM
s = s[:a] + CFG + s[b:]
s = s.replace("log = io.open(D + 'render1212.txt'", "log = io.open(D + 'render1213.txt'")
# 🆕 早めのスクロール＝1周の字幕（行＋最後の oshinavi.jp）を何周か縦に重ねる
old = "SH = BOT - TOP\ndist = max(0, strip.height - SH)\n"
new = ("SH = BOT - TOP\n"
       "_h1 = strip.height\n"
       "# 🆕 全部の行を1周は必ず流し、余る時間は次の周を「行の切れ目まで」流して、最後は oshinavi.jp の締めでそろえる（速さは minsp 前後）\n"
       "_target = CFG.get('minsp', 0) * (T1 - T0) + SH\n"
       "_nf = max(1, int(_target // _h1))\n"
       "_rem = _target - _nf * _h1\n"
       "_cum = [PADT]\n"
       "for _x in LAY:\n"
       "    _cum.append(_cum[-1] + _x[-1])\n"
       "_k = max([j for j in range(len(_cum)) if _cum[j] + ENDH <= _rem] or [0])\n"
       "_ph = (_cum[_k] + ENDH) if _k >= 2 else 0\n"
       "_st = Image.new('RGBA', (strip.width, _h1 * _nf + _ph), (0, 0, 0, 0))\n"
       "for _j in range(_nf):\n"
       "    _st.alpha_composite(strip, (0, _h1 * _j))\n"
       "if _ph:\n"
       "    _st.alpha_composite(strip.crop((0, 0, strip.width, _cum[_k])), (0, _h1 * _nf))\n"
       "    _st.alpha_composite(strip.crop((0, _h1 - ENDH, strip.width, _h1)), (0, _h1 * _nf + _cum[_k]))\n"
       "strip = _st\n"
       "log.write('字幕 1周 %d px・%d周＋次の周の %d 行\\n' % (_h1, _nf, _k if _ph else 0))\n"
       "dist = max(0, strip.height - SH)\n")
assert s.count(old) == 1
s = s.replace(old, new)
# 舞台の見せ方は 12/13 の stage1213.py に差し替え（12/12 の stage_dance を外して入れ直す）
a = s.index('# ---- 🆕12/12 横一列の5人のそろった踊り')
b = s.index("\n\ndef frame(t):\n")
STAGE = io.open(V + 'stage1213.py', encoding='utf-8').read()
s = s[:a] + STAGE + s[b:]
s = s.replace("# 12/12(土)発売のまとめ（render1211.py の写し・mk_render1212.py で作った）", "# 12/13(日)発売のまとめ（render1212.py の写し・mk_render1213.py で作った）", 1)
assert 'stage_dance' in s and 'matome1212' not in s and '_nf' in s and 'NOTES' in s
io.open(V + 'render1213.py', 'w', encoding='utf-8').write(s)
print('ok')
