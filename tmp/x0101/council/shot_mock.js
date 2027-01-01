// 見本を携帯の幅で動かして撮る
const fs = require('fs');
let pw; for (const n of ['playwright', 'playwright-core', 'puppeteer', 'puppeteer-core']) { try { pw = [n, require(n)]; break } catch (e) {} }
console.log(pw ? pw[0] : 'ブラウザーの道具なし');
