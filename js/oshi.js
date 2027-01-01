/* マイ推し・友だちに送る（2027-01-01 すちこ「付けて」）
   名前のページ（artist/<番号>.html）＝h1 の下にボタン2つ／my.html＝入れた名前の一覧。
   入れた番号はその人の携帯の中だけ（localStorage "oshi_my" = [{n:番号, t:名前}]）。サーバーには送らない。
   消えた時は my.html?my=50-36386 のリンクで戻す。 */
(function () {
  "use strict";
  var KEY = "oshi_my", SITE = "https://oshinavi.jp/";
  var mem = [], canSave = true;
  function load() {
    try {
      var a = JSON.parse(localStorage.getItem(KEY) || "[]");
      return Array.isArray(a) ? a.filter(function (x) { return x && /^\d{1,7}$/.test(x.n); }) : [];
    } catch (e) { canSave = false; return mem; }
  }
  function save(a) { mem = a; try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) { canSave = false; } }
  function has(n) { return load().some(function (x) { return x.n === n; }); }
  function ga(name) { try { if (window.gtag) window.gtag("event", name); } catch (e) {} }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  var css = ".os-bar{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}" +
    ".os-b{font:inherit;font-size:15px;font-weight:800;min-height:46px;padding:0 18px;border-radius:99px;cursor:pointer;color:#fff;text-decoration:none;display:inline-flex;align-items:center;justify-content:center;border:2px solid #ff2fb4;background:#4a0f36;word-break:normal}" +
    ".os-b[aria-pressed=true]{background:#d91391}.os-b.g{border-color:#2fb81a;background:#0f4a08}.os-b.c{border-color:#19a9c0;background:#08384a}" +
    ".os-b:active{transform:translateY(2px)}.os-b:focus-visible{outline:3px solid #19e6ff;outline-offset:2px}" +
    ".os-go{font-size:14px;align-self:center}" +
    ".os-d{width:min(440px,calc(100% - 24px));box-sizing:border-box;border:2px solid #19e6ff;border-radius:16px;background:#0b1424;color:#fff;padding:18px}" +
    ".os-d::backdrop{background:rgba(0,0,0,.72)}.os-d h2{margin:0 0 8px;padding:0;border:0;font-size:19px;color:#fff}.os-d .os-b{width:100%;box-sizing:border-box;margin-top:8px}" +
    ".os-m{white-space:pre-wrap;overflow-wrap:anywhere;background:#04070f;border-radius:10px;padding:12px;font-size:15px;margin:8px 0}";
  document.head.appendChild(el("style", "", css));

  function sheet(title, msg, note) {
    var d = el("dialog", "os-d"), m = el("p", "os-m", msg);
    d.appendChild(el("h2", "", title));
    if (note) d.appendChild(el("p", "", note));
    d.appendChild(m);
    var line = el("a", "os-b g", "LINE で送る");
    line.href = "https://line.me/R/share?text=" + encodeURIComponent(msg); line.target = "_blank"; line.rel = "noopener";
    d.appendChild(line);
    if (navigator.share) {
      var s = el("button", "os-b c", "ほかのアプリで送る"); s.type = "button";
      s.onclick = function () { navigator.share({ text: msg }).catch(function () {}); };
      d.appendChild(s);
    }
    var c = el("button", "os-b c", "文とリンクをコピー"); c.type = "button";
    c.onclick = function () {
      var hand = function () { getSelection().selectAllChildren(m); c.textContent = "上の文を長押しでコピーしてください"; };
      try { navigator.clipboard.writeText(msg).then(function () { c.textContent = "コピーしました"; }, hand); } catch (e) { hand(); }
    };
    d.appendChild(c);
    var x = el("button", "os-b", "閉じる"); x.type = "button"; x.onclick = function () { d.close(); };
    d.appendChild(x);
    d.addEventListener("close", function () { d.remove(); });
    document.body.appendChild(d);
    if (d.showModal) d.showModal(); else d.setAttribute("open", "");
  }

  /* 名前のページの先頭の行（いま受付中／次の発売）を読む */
  function lines(doc) {
    return [].slice.call(doc.querySelectorAll("p.pre")).map(function (p) { return p.textContent.replace(/\s+/g, " ").trim(); });
  }
  function nameOf(doc) { var h = doc.querySelector("h1"); return h ? h.textContent.replace(/\s*のチケット発売日\s*$/, "").trim() : ""; }

  var art = location.pathname.match(/\/artist\/(\d{1,7})(?:\.html)?$/);
  if (art) {
    var num = art[1], name = nameOf(document), h1 = document.querySelector("h1");
    if (!h1 || !name) return;
    var bar = el("div", "os-bar"), fav = el("button", "os-b"), send = el("button", "os-b g", "友だちに送る"), go = el("a", "os-go", "マイ推しを見る");
    fav.type = send.type = "button"; go.href = "../my.html";
    var draw = function () { var on = has(num); fav.setAttribute("aria-pressed", on); fav.textContent = on ? "♥ マイ推しに入ってます" : "♡ マイ推しに入れる"; go.hidden = !load().length; };
    fav.onclick = function () {
      var a = load(), on = has(num);
      save(on ? a.filter(function (x) { return x.n !== num; }) : a.concat([{ n: num, t: name }]));
      ga(on ? "my_oshi_remove" : "my_oshi_add"); draw();
      if (!canSave) fav.textContent = "この画面では覚えられません";
    };
    send.onclick = function () {
      var l = lines(document).filter(function (t) { return !/ありません/.test(t); })[0];
      ga("share_open");
      sheet("友だちに送る", name + "のチケット情報\n" + (l ? l + "\n" : "") + SITE + "artist/" + num + ".html");
    };
    bar.appendChild(fav); bar.appendChild(send); bar.appendChild(go);
    var at = h1, n; while ((n = at.nextElementSibling) && n.matches("p.pre")) at = n;
    at.parentNode.insertBefore(bar, at.nextSibling); draw();
    return;
  }

  var box = document.getElementById("my-list");
  if (!box) return;
  var back = (window.__my || "").split("-").filter(function (x) { return /^\d{1,7}$/.test(x); }).slice(0, 100);
  if (back.length) {
    var cur = load();
    back.forEach(function (x) { if (!cur.some(function (y) { return y.n === x; })) cur.push({ n: x, t: "" }); });
    save(cur); ga("my_oshi_restore");
  }
  function list() {
    var a = load(); box.textContent = ""; document.getElementById("my-empty").hidden = !!a.length; document.getElementById("my-send").hidden = !a.length;
    a.forEach(function (x) {
      var c = el("div", "ev"), nm = el("a", "n", x.t || "読み込み中…"), info = el("p", "pre", "読み込み中…"), rm = el("button", "os-b", "はずす");
      nm.href = "artist/" + x.n + ".html"; rm.type = "button";
      rm.onclick = function () { save(load().filter(function (y) { return y.n !== x.n; })); ga("my_oshi_remove"); list(); };
      c.appendChild(nm); c.appendChild(info); c.appendChild(rm); box.appendChild(c);
      fetch("artist/" + x.n + ".html").then(function (r) { if (!r.ok) throw r.status; return r.text(); }).then(function (t) {
        var d = new DOMParser().parseFromString(t, "text/html"), name = nameOf(d), l = lines(d);
        if (!name) throw 0;
        nm.textContent = name; info.textContent = l.length ? l.join("\n") : "いま受付中のチケットがあります。くわしくは名前を押してください。";
        if (name !== x.t) save(load().map(function (y) { return y.n === x.n ? { n: y.n, t: name } : y; }));
      }).catch(function (e) { nm.textContent = x.t || "名前を読めませんでした"; info.textContent = e === 404 ? "このページはなくなりました。" : "いま読み込めませんでした。あとで開き直してください。"; });
    });
  }
  document.getElementById("my-send").onclick = function () {
    var a = load(); ga("my_oshi_send");
    sheet("マイ推しを自分に送る", "わたしのマイ推し（" + a.map(function (x) { return x.t; }).filter(Boolean).join("、") + "）\n" + SITE + "my.html?my=" + a.map(function (x) { return x.n; }).join("-"), "このリンクを取っておけば、消えた時も、別の携帯でも元に戻せます。");
  };
  list();
})();
