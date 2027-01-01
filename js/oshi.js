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

  /* トップのカード（2027-01-01 すちこ「本体には入ってないの？」）＝カードが画面に足されるたびに、ボタンを3つ足す */
  var evList = document.getElementById("eventList");
  if (evList && typeof EVENTS !== "undefined") {
    document.head.appendChild(el("style", "", ".event-card .ticket-section{padding-bottom:4px}.os-card{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:9px;margin:8px 8px 10px}.event-card .os-my{display:block;width:calc(100% - 16px);margin:10px 8px 2px;min-height:48px;font-size:15px}.event-card .os-my[hidden]{display:none}@media (min-width:700px){.os-card,.event-card .os-my{max-width:600px;margin-left:auto;margin-right:auto}}" +
      ".os-card .os-b{white-space:pre-line;font-size:13px;min-height:44px;padding:4px 6px;border-width:1.5px;line-height:1.25}.os-card .os-b.g{background:#06c755;border-color:#5dffa0;color:#fff;box-shadow:0 0 10px rgba(6,199,85,.65)}.os-card .os-b.c{background:#0a6cff;border-color:#5cc8ff;color:#fff;box-shadow:0 0 12px rgba(30,140,255,.9)}.os-list{max-height:52vh;overflow:auto}.os-list .os-m{margin:10px 0 0}"));
    var byId = {}, map = null, wait = null;
    var evOf = function (id) { if (!byId[id]) byId[id] = EVENTS.find(function (e) { return String(e.id) === id; }); return byId[id]; };
    /* カード→名前のページの番号の表（build_artist_pages.py が作る）。押した時か、マイ推しがある人だけ読む */
    var getMap = function () {
      if (!wait) wait = fetch("js/ev_artists.json").then(function (r) { if (!r.ok) throw r.status; return r.json(); }).then(function (m) { map = m; return m; }).catch(function (e) { wait = null; throw e; });
      return wait;
    };
    var people = function (id) { return ((map && map.e[id]) || []).map(function (n) { return { n: String(n), t: map.n[n] }; }); };
    var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
    /* これから来る発売・締切（売り切れと、締切の分からない枠は出さない） */
    var dates = function (ev) {
      var out = [], now = new Date(), td = now.getFullYear() + "-" + p2(now.getMonth() + 1) + "-" + p2(now.getDate());
      (ev.tickets || []).forEach(function (t) {
        if (t.soldout) return;
        var ty = t.type || "", tail = ty.replace(/^.*[）)]/, ""), label = ty.slice(0, ty.length - tail.length) || ty.replace(/\s*〜.*$/, "");
        var sale = saleStartPending(t), day, tm;
        if (sale) { day = t.startDate; tm = tail.match(/(\d{1,2}):(\d{2})\s*(?:発売|販売開始|受付)/); }
        else {
          if (t.saleEndUnknown || t.saleUntilSoldOut || !/〜\s*(?:R\d+年\s*)?\d{1,2}\/\d{1,2}/.test(tail)) return;
          day = t.date; tm = tail.match(/〜\s*(?:R\d+年\s*)?\d{1,2}\/\d{1,2}\s*(\d{1,2}):(\d{2})/);
        }
        if (!day || day < td) return;
        var hm = tm ? p2(+tm[1]) + ":" + tm[2] : "";
        if (hm && new Date(day + "T" + hm + ":00+09:00") < now) return;
        out.push({ k: sale ? "発売" : "締切", d: day, h: hm, l: label, u: t.url || "" });
      });
      return out.sort(function (x, y) { return (x.d + x.h) < (y.d + y.h) ? -1 : 1; });
    };
    var when = function (x) { var q = x.d.split("-"); return +q[1] + "/" + +q[2] + "(" + "日月火水木金土".charAt(new Date(+q[0], q[1] - 1, +q[2]).getDay()) + ")" + (x.h ? " " + x.h : "") + " " + x.k; };
    var span = function (x) {   /* 発売＝その時刻から30分／締切＝締切までの1時間／時刻なし＝終日 */
      if (!x.h) { var q = x.d.split("-"), n = new Date(Date.UTC(+q[0], q[1] - 1, +q[2] + 1)); return [x.d.replace(/-/g, ""), n.toISOString().slice(0, 10).replace(/-/g, "")]; }
      var b = new Date(x.d + "T" + x.h + ":00+09:00").getTime(), f = function (v) { return new Date(v).toISOString().replace(/[-:]|\.\d{3}/g, ""); };
      return x.k === "発売" ? [f(b), f(b + 18e5)] : [f(b - 36e5), f(b)];
    };
    var linkOf = function (ev, ps) { return ps.length === 1 ? SITE + "artist/" + ps[0].n + ".html" : SITE + "?q=" + encodeURIComponent(ev.name); };
    var frame = function (title) {
      var d = el("dialog", "os-d"), body = el("div", "os-list"), x = el("button", "os-b", "閉じる");
      x.type = "button"; x.onclick = function () { d.close(); }; d.appendChild(el("h2", "", title)); d.appendChild(body); d.appendChild(x);
      d.addEventListener("close", function () { d.remove(); }); document.body.appendChild(d);
      if (d.showModal) d.showModal(); else d.setAttribute("open", "");
      return body;
    };
    var calendar = function (ev) {
      var b = frame("カレンダーに入れる");
      b.appendChild(el("p", "note", "発売日や締切があとで変わっても、カレンダーの予定は自動では直りません。"));
      dates(ev).forEach(function (x) {
        var s = span(x), title = "【" + x.k + "】" + ev.name, memo = x.l + "\n" + (ev.venue || "") + "\n" + (x.u || linkOf(ev, people(String(ev.id)))) + "\n日時は変わることがあります。売り場で確かめてください。";
        b.appendChild(el("p", "os-m", when(x) + "\n" + x.l));
        var g = el("a", "os-b c", "Google カレンダー"); g.target = "_blank"; g.rel = "noopener";
        g.href = "https://calendar.google.com/calendar/render?action=TEMPLATE&ctz=Asia%2FTokyo&dates=" + s.join("%2F") + "&text=" + encodeURIComponent(title) + "&details=" + encodeURIComponent(memo);
        b.appendChild(g);
        var esc = function (v) { return v.replace(/([\\;,])/g, "\\$1").replace(/\n/g, "\\n"); }, all = !x.h ? ";VALUE=DATE" : "";
        var ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//OSHINAVI//JP", "BEGIN:VEVENT", "UID:" + ev.id + "-" + s[0] + "@oshinavi.jp", "DTSTAMP:" + new Date().toISOString().replace(/[-:]|\.\d{3}/g, ""),
          "DTSTART" + all + ":" + s[0], "DTEND" + all + ":" + s[1], "SUMMARY:" + esc(title), "DESCRIPTION:" + esc(memo), "END:VEVENT", "END:VCALENDAR", ""].join("\r\n");
        var i = el("a", "os-b c", "iPhone などのカレンダー"); i.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar;charset=utf-8" })); i.download = "oshinavi.ics";
        b.appendChild(i);
      });
    };
    var mark = function (card) {
      var b = card.querySelector(".os-my"); if (!b || !map) return;
      var ps = people(card.dataset.id), on = ps.some(function (x) { return has(x.n); });
      b.hidden = !ps.length;   /* 名前のページがない公演には出さない */
      b.setAttribute("aria-pressed", on); b.textContent = on ? "♥ マイ推しに入っています" : "♡ マイ推しに入れる";
    };
    var markAll = function () { [].forEach.call(evList.querySelectorAll(".event-card"), mark); };
    var flip = function (x) { var on = has(x.n), a = load(); save(on ? a.filter(function (y) { return y.n !== x.n; }) : a.concat([x])); ga(on ? "my_oshi_remove" : "my_oshi_add"); markAll(); return !on; };
    var favorite = function (ev, btn) {
      getMap().then(function () {
        var ps = people(String(ev.id)), b;
        if (ps.length === 1) { flip(ps[0]); if (!canSave) btn.textContent = "覚えられません"; return; }
        b = frame(ps.length ? "だれをマイ推しに入れる？" : "マイ推し");
        if (!ps.length) { b.appendChild(el("p", "", "この公演は、まだ名前のページがないので入れられません。")); return; }
        ps.forEach(function (x) {
          var c = el("button", "os-b"), draw = function () { var on = has(x.n); c.setAttribute("aria-pressed", on); c.textContent = (on ? "♥ " : "♡ ") + x.t; };
          c.type = "button"; c.onclick = function () { flip(x); draw(); }; draw(); b.appendChild(c);
        });
      }).catch(function () { btn.textContent = "読めませんでした"; });
    };
    var share = function (ev) {
      var go = function () {
        var x = dates(ev)[0]; ga("share_open");
        sheet("友だちに送る", ev.name + "\n" + (ev.dateLabel || "") + "\n" + (x ? when(x) + "：" + x.l + "\n" : "") + linkOf(ev, people(String(ev.id))));
      };
      getMap().then(go, go);
    };
    var dress = function (card) {
      if (card.querySelector(".os-card")) return;
      var ev = evOf(card.dataset.id), sec = card.querySelector(".ticket-section"); if (!ev || !sec) return;
      var bar = el("div", "os-card"), m = el("button", "os-b os-my", "♡ マイ推しに入れる"), s = el("button", "os-b g", "友だちに送る"), c = el("button", "os-b c", "カレンダーに\n予定を入れる");
      m.type = s.type = c.type = "button"; m.setAttribute("aria-pressed", "false");
      m.onclick = function () { favorite(ev, m); }; s.onclick = function () { share(ev); }; c.onclick = function () { ga("cal_open"); calendar(ev); };
      bar.appendChild(s); if (dates(ev).length) bar.appendChild(c);
      card.insertBefore(m, sec); card.insertBefore(bar, sec.nextSibling); mark(card);   /* すちこ：マイ推しは券の上に長く・ほかの2つはホテルの上 */
    };
    var all = function () { [].forEach.call(evList.querySelectorAll(".event-card"), dress); };
    new MutationObserver(all).observe(evList, { childList: true }); all();
    var early = function () { getMap().then(markAll, function () {}); };   /* 画面が出たあとで表を読む */
    if (load().length || document.readyState === "complete") early(); else window.addEventListener("load", function () { setTimeout(early, 1500); });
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
