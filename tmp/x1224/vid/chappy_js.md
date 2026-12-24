# チャッピーに絵を続けて頼む道具（12/25 夜中に使った形・1枚 約50秒）
チャット＝https://chatgpt.com/c/6ab4524c-80b8-83e8-b6b7-281d70f5efdf （キャラクター着席編集）

## 1枚ごとの流れ（browser_batch 1回に1枚だけ＝2枚入れると待ち切れになる・1回に送る絵は合計10MBまで）
file_upload（「写真を添付」の ref）→ wait 4〜5秒 → 入力欄の ref をクリック → javascript `__put(...)` → `await __send()` → wait 10 → `await __wait()` ×2 → `await __wait(20000)` → `await __save2('名前.png')` → wait 2 → Read で目で見る
- 上限の時は __save2 が「利用枠が足りない…◯:◯◯ 以降」の文を出して止まる（前の絵を違う名前で保存しない）

## 目で見ること
おさげは左右1本ずつの2本か（3本になりやすい・s03_q3 と s11_q は直した）／背景が別の場面に化けていないか（背景の物を1つずつ名指しすると保たれる）／腕2本／oshinavi.jp の綴り

## 最初に1回入れる JS
```js
window.__last=()=>{const a=[...document.querySelectorAll('main img')].filter(i=>i.naturalWidth>1000&&/^生成/.test(i.alt));return a.length?a[a.length-1].src:''};
window.__before=window.__last();
window.__stop=()=>[...document.querySelectorAll('button')].some(b=>/stop/.test(b.getAttribute('data-testid')||'')||/停止|中止/.test(b.getAttribute('aria-label')||''));
window.__wait=async(ms=38000)=>{const t=Date.now();while(Date.now()-t<ms){await new Promise(r=>setTimeout(r,2000));if(!window.__stop()&&window.__last()!==window.__before)return 'done'}return 'waiting stop='+window.__stop()+' tail='+document.querySelector('main').innerText.slice(-160)};
window.__save=async(n)=>{const b=await (await fetch(window.__last())).blob();const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=n;document.body.appendChild(a);a.click();a.remove();return n+' '+b.size+' '+b.type};
window.__save2=async(n)=>{if(window.__stop()||window.__last()===window.__before)throw new Error('not done: '+document.querySelector('main').innerText.slice(-200));return await window.__save(n)};
window.__send=async()=>{for(let k=0;k<30;k++){const b=[...document.querySelectorAll('form button')].find(b=>b.getAttribute('aria-label')==='送信');if(b&&!b.disabled){window.__before=window.__last();b.click();return 'sent'}await new Promise(r=>setTimeout(r,1000))}throw new Error('no send')};
window.__put=(t)=>{const e=document.activeElement;if(!(e&&(e.isContentEditable||e.tagName==='TEXTAREA')))throw new Error('no focus');document.execCommand('insertText',false,t);return (e.innerText||e.value||'').slice(0,60)+' … len '+(e.innerText||e.value||'').length};
window.__tail='姐さんの見た目は添付と同じ（ピンクのおさげの三つ編みは左右1本ずつでちょうど2本・赤いベロアに金とパールの飾りのカチューシャ・あごにうっすら水色の剃り跡・黄色い花のイヤリング・からし色のマフラー・紺のコート）。ぶんちゃんは黒っぽい焦げ茶のしまに白多め、ララちゃんは三毛で赤い首輪に鈴。同じ切り絵の絵柄。腕はちょうど2本。横長3：2、文字は入れない。';
// 間の絵（_q と _q3 を添付）: n='12枚目', bg=背景の物, act=動き
window.__mid=(n,bg,act)=>'【お笑い'+n+'・間の絵】添付は同じ場面の2枚です（1枚目＝始まり、2枚目＝終わり）。この2枚のちょうど間の瞬間を1枚描いてください。カメラの位置と背景（'+bg+'）は2枚とまったく同じ場所と大きさのまま、ほかの場面の背景を混ぜない。'+act+window.__tail;
// 2コマ目（_q だけ添付）
window.__nxt=(n,bg,act)=>'【お笑い'+n+'・2秒後】添付1枚だけです。この絵と同じ場面の2秒後を描いてください。カメラの位置と背景（'+bg+'）は添付とまったく同じ場所と大きさのまま、ほかの場面の背景を混ぜない。変えるのは人とねこの動きだけ＝'+act+window.__tail;
// 1コマ目の構図変え（_p だけ添付）: sc=場面, comp=構図
window.__new=(n,sc,comp)=>'【お笑い'+n+'・構図を変えて】添付1枚だけです。同じ場面（'+sc+'・同じ登場人物・同じ切り絵の絵柄）を、カメラの位置を変えて描いてください。🚨構図＝'+comp+window.__tail;
// s11 だけ: 文字の指定を差し替える
window.__moji=t=>t.replace('文字は入れない。','文字は切符の中の小文字の「oshinavi.jp」だけ（綴りは o-s-h-i-n-a-v-i . j-p・添付と同じ字の形）。');
```

## 上限で描けなかった頼み（そのまま送り直す）
- s11_q2：背景＝空の大きなチケットとその文字・星・山・町の家と橋・灯り・椿・丘／動き＝姐さんは丘の上で左へ踏み出し、ひざを曲げてこれから跳ぶところ、片手をチケットのほうへ上げかけている。ぶんちゃんは顔を上げる。ララちゃんは屋根の上で腰を浮かせて両前足を上げかけている。（__moji で包む）
- s12_q：場面＝屋台にもどって、おでんの器の中に光る金色のチケットが1枚見つかる・提灯・湯のみ／構図＝おでんの器を真上からのぞきこむ。丸い器が画面の下半分に大きく写り、大根・たまご・こんにゃく・ちくわ・昆布のまん中に金色に光る無地のチケットが1枚。姐さんは器の向こう側（画面の上のまん中）から、台に両手をついて器をのぞきこみ、やさしくほほえんでいる（顔を下に向けているのでおでことカチューシャがよく見える）。ぶんちゃんは姐さんの胸元ですやすや眠る。ララちゃんは画面の右上の屋根の端で丸くなる。姐さんを左に置かない。
