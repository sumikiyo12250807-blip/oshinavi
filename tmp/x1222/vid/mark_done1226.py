import pathlib, sys
# 使い方: python mark_done1226.py owarai 2 11 ＝お笑いの2〜11枚目に✅
part, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
p = pathlib.Path('C:/Users/user/oshinavi/tmp/x1222/vid/prompts1226.md')
t = p.read_text(encoding='utf-8')
head = '## お笑い' if part == 'owarai' else '## J-POP'
i = t.index(head)
j = t.find('\n## ', i + 3)
j = len(t) if j < 0 else j
sec = t[i:j]
for n in range(a, b + 1):
    sec = sec.replace('- s%02d ' % n, '- s%02d ✅ ' % n, 1)
t = t[:i] + sec + t[j:]
p.write_text(t, encoding='utf-8')
print('✅の数', sec.count('✅'))
