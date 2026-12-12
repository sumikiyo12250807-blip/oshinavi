import sys
sys.stdout.reconfigure(encoding='utf-8')
L = open(r'C:\Users\user\oshinavi\tmp\x1212\vid\sns_1216.txt', encoding='utf-8').read().split('\n')
for i, l in enumerate(L, 1):
    if l.startswith('YouTube'):
        t = l.split('：', 1)[1]
        print(i, len(t), t.count('#'))
    if l.startswith('#'):
        print(i, 'tags', l.count('#'))
