// index.html の宿のボタンの行き先を作るところをそのまま取り出し、キボリノコンノ展（3410）ほかで動かす（見るだけ）
const fs = require('fs');
const s = fs.readFileSync('C:/Users/user/oshinavi/index.html', 'utf8');
const a = s.indexOf('    const HOTEL_VC = ');
const b = s.indexOf('})();', s.indexOf('const hotelHref = (() => {')) + 5;
const code = s.slice(a, b);
const i = s.indexOf('const EVENTS = [') + 'const EVENTS = '.length;
let depth = 0, j = i;
for (; j < s.length; j++) { const c = s[j]; if (c === '[') depth++; else if (c === ']') { depth--; if (!depth) break; } else if (c === '"') { j++; while (s[j] !== '"') { if (s[j] === '\\') j++; j++; } } }
const E = JSON.parse(s.slice(i, j + 1));
for (const id of [3410, 61860]) {
  const ev = E.find(e => e.id === id);
  const f = new Function('ev', code + '\nreturn [hotelDest, decodeURIComponent(hotelHref)];');
  console.log(id, f(ev));
}
