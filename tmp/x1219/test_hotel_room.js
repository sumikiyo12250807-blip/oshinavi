// 宿のボタンの部屋の名前を外す正規表現を、index.html から取り出して見本の会場で試す（見るだけ）
const fs = require('fs');
const s = fs.readFileSync('C:/Users/user/oshinavi/index.html', 'utf8');
const m = s.match(/const _room = dest\.match\((\/.*\/)\);/);
const re = eval(m[1]);
for (const v of ['出島メッセ長崎 イベント・展示ホールB', '小牧市市民会館 大ホール', '東京国際フォーラム ホールA', '新国立劇場 小劇場', 'COOL JAPAN PARK OSAKA TTホール', 'Zepp Haneda', 'サントリーホール ブルーローズ', '銀座 王子ホール', '日本武道館', 'よしもと福岡 大和証券劇場', '東京オペラシティ コンサートホール:タケミツメモリアル', 'IMM THEATER']) {
  const r = v.match(re);
  console.log(v, '→', r ? r[1].trim() : '(そのまま)');
}
