# 売り場のページの中身だけ（メニューと注意書きを飛ばす・読むだけ）
import io, re, sys
sys.stdout.reconfigure(encoding='utf-8')
D = 'C:/Users/user/AppData/Local/Temp/claude/s/509749287579/scratchpad/x0102src/'
SKIP = re.compile('電子チケット|身分証|プロフィール|インストール|携帯電話|払戻|ご了承|FAQ|アプリ|禁止|ご案内|システム利用料|手数料|コピー|HTML|iframe')
for k in sys.argv[1].split(','):
    s = io.open(D + k + '.txt', encoding='utf-8').read()
    i = s.rfind('\nクリア\n検索\n')
    if i < 0: i = s.find('\nイベント詳細\n')
    if i < 0: i = 0
    L = [l for l in s[i:].split('\n') if l.strip() and not SKIP.search(l)]
    print('\n######', k); print(' / '.join(L)[:int(sys.argv[2])])
