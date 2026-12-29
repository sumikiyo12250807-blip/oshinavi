# J-POP の湯気：濃淡をはっきり・白くなりきる時間を短く・「もわ〜ん」の字を湯気の中に
import io
S = 'C:/Users/user/oshinavi/tmp/video/stage_shin0102.py'; s = io.open(S, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
rep("col = np.float32([226, 235, 239]) + (n[..., None] - .5) * np.float32([44, 32, 28])", "nn = np.clip((n - .5) * 1.9, -.5, .5)[..., None]; col = np.float32([204, 222, 232]) + nn * np.float32([100, 66, 46])")
rep("[..., None] * .95; ", "[..., None] * .93; ")
rep("pic = _steamP(pic, 1.0 if c > .82 else _ease(c / .82), t)", '''pic = _steamP(pic, 1.0 if c > .92 else _ease(c / .92), t); pic = _mowaP(pic, _ease(min(1.0, max(0.0, (c - .35) / .4))), t - min(STs[1:], key=lambda x: abs(t - x)))''')
rep("    # ---- 額\n", '''        def _mowaP(pic, a, dt):                           # 湯気の中の「もわ〜ん」
            if a <= 0: return pic
            S_ = 2; g = Image.new('RGBA', (PWs * S_, PHs * S_), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g); fo = _FNs(104 * S_)
            for i, ch in enumerate('もわ〜ん'): d_.text(((PWs / 2 + (i - 1.5) * 122) * S_, (PHs / 2 + 26 * math.sin(i * 1.3 + dt * 5) - dt * 60) * S_), ch, font=fo, fill=(38, 116, 150, int(235 * a)), anchor='mm', stroke_width=7 * S_, stroke_fill=(255, 255, 255, int(235 * a)))
            pic = pic.convert('RGBA'); pic.alpha_composite(g.resize((PWs, PHs), Image.LANCZOS)); return pic.convert('RGB')

    # ---- 額
''')
compile(s, S, 'exec'); io.open(S, 'w', encoding='utf-8').write(s); print('ok')
