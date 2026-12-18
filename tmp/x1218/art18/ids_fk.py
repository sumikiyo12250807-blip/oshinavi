import io, sys
sys.path.insert(0, 'C:/Users/user/oshinavi/tools')
import compact_events as C
E = C.load(io.open('C:/Users/user/oshinavi/index.html', encoding='utf-8', newline='').read())
fk = [str(e['id']) for e in E if '福岡よしもとお笑いライブ' in (e.get('name') or '') and '2027-02' <= (e.get('date') or '') < '2027-03']
sc = [str(e['id']) for e in E if 'SCORE!!' in (e.get('name') or '')]
kz = [str(e['id']) for e in E if '数原龍友' in (e.get('artist') or '') + (e.get('name') or '')]
print('fk', ','.join(fk)); print('sc', ','.join(sc)); print('kz', ','.join(kz))
