# 12/31 5:17 商品名とカードの公演を1つずつ読んで、本人のCDと確かめた名前だけ ok:true（ほかは付けない）
import io, json, os
os.chdir('C:/Users/user/oshinavi')
P = 'tmp/amazon_cd_probe.json'
J = json.load(io.open(P, encoding='utf-8'))
OK = '''juice=juice|alternationofgenerations|えんそく|東海大学付属高輪台高等学校吹奏楽部|アイリフドーパ|おだともあき|アルテミスの翼|chanty|irabbits|おちゃメンタル☆パーティー|riskymelody|ゆるめるモ!|宮谷理香|stancepunks|カメレオ|未唯mie|髙橋望|つばきファクトリー|aぇ!group|櫻坂46|thebandapart|スーパー登山部|女王蜂|小曽根真|杉本恭一|candytune|亀井聖矢|sumika|矢沢永吉|penthouse|フラワーカンパニーズ|m!lk|hana|布袋寅泰|soil&“pimp”sessions|t-square|ぶいすぽっ!|神保彰|なみだ色の消しごむ|akiko|ヒビナオヒロ|ニューロティカ|斎藤誠|ozrosaurus|パンダドラゴン|princessprincess|こみっきゅおん!|パシフィックフィルハーモニア東京|tomorrowxtogether|rhymester|高野寛|ashdahero|mardelas|北村朋幹(ピアノ)|cion|東京ディズニーシー|ilife!|josejames|reirie|怪人二十面奏|奇妙礼太郎|きいやま商店|猪居亜美'''.split('|')
miss = [k for k in OK if k not in J or J[k]['n'] < 1]
assert not miss, miss
for k in OK: J[k]['ok'] = True
s = json.dumps(J, ensure_ascii=False, indent=0)
with io.open(P, 'w', encoding='utf-8') as f: f.write(s)
print('ok', len(OK), '付けない', [J[k]['name'] for k in J if J[k]['n'] >= 1 and not J[k].get('ok')])
