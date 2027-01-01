# 本体のカードに マイ推し・友だちに送る・カレンダー を付ける（1回だけ回す）
import io
# --- js/oshi.js
p = 'js/oshi.js'; s = io.open(p, encoding='utf-8', newline='').read(); assert 'ev_artists' not in s and '\r\n' not in s
a = '  var box = document.getElementById("my-list");\n  if (!box) return;\n'; assert s.count(a) == 1
home = r'''  /* トップのカード（2027-01-01 すちこ「本体には入ってないの？」）＝カードが画面に足されるたびに、券の下へボタンを3つ足す */
  var evList = document.getElementById("eventList");
  if (evList && typeof EVENTS !== "undefined") {
    document.head.appendChild(el("style", "", ".os-card{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr));gap:7px;margin:4px 10px 8px}" +
      ".os-card .os-b{font-size:13px;min-height:44px;padding:4px 6px;border-width:1.5px;line-height:1.25}.os-list{max-height:52vh;overflow:auto}.os-list .os-m{margin:10px 0 0}"));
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
      var b = card.querySelector(".os-card .os-b"); if (!b || !map) return;
      var on = people(card.dataset.id).some(function (x) { return has(x.n); });
      b.setAttribute("aria-pressed", on); b.textContent = on ? "♥ マイ推し" : "♡ マイ推し";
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
      var ev = evOf(card.dataset.id), foot = card.querySelector(".card-footer"); if (!ev || !foot) return;
      var bar = el("div", "os-card"), m = el("button", "os-b", "♡ マイ推し"), s = el("button", "os-b g", "友だちに送る"), c = el("button", "os-b c", "カレンダー");
      m.type = s.type = c.type = "button"; m.setAttribute("aria-pressed", "false");
      m.onclick = function () { favorite(ev, m); }; s.onclick = function () { share(ev); }; c.onclick = function () { ga("cal_open"); calendar(ev); };
      bar.appendChild(m); bar.appendChild(s); if (dates(ev).length) bar.appendChild(c);
      card.insertBefore(bar, foot); mark(card);
    };
    var all = function () { [].forEach.call(evList.querySelectorAll(".event-card"), dress); };
    new MutationObserver(all).observe(evList, { childList: true }); all();
    if (load().length) getMap().then(markAll, function () {});
    return;
  }

'''
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, home + a))
# --- 名前のページを作る時に カード→番号 の表も作る
p = 'tools/build_artist_pages.py'; s = io.open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
a = '    json.dump(reg, open(REG, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)' + nl; assert s.count(a) == 1 and 'ev_artists' not in s
add = '''    # 🆕2027-01-01 トップのカードの「マイ推し」（js/oshi.js）が使う表＝カードの番号→名前のページの番号。新着のカードは、もうページのある名前だけ
    em, nm_of = defaultdict(list), {}
    for k, g in ranked:
        nm_of[reg[k]] = g["name"]
        for _, ev, _ in g["items"]:
            if reg[k] not in em[ev["id"]]:
                em[ev["id"]].append(reg[k])
    on = dict(ranked)
    for ev in A.extract_events_array("index.html"):
        if ev.get("genre") == "new" and cast_ok(ev):
            for nm in artist_names(ev):
                k = norm(nm)
                if k in on and reg[k] not in em[ev["id"]]:
                    em[ev["id"]].append(reg[k])
    json.dump({"n": nm_of, "e": {k: v for k, v in em.items() if v}}, open("js/ev_artists.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
'''.replace('\n', nl)
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, a + add))
p = 'tmp/x1112/commit.py'; s = io.open(p, encoding='utf-8', newline='').read(); a = "'artists.html', 'sitemap.xml', 'artist',"; assert s.count(a) == 1
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, a + " 'js',"))
p = 'my.html'; s = io.open(p, encoding='utf-8', newline='').read(); a = '<a href="artists.html">アーティスト一覧</a>から名前を開いて、「マイ推しに入れる」を押してください。'; assert s.count(a) == 1
io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(a, '<a href="index.html">トップ</a>のカードの「♡ マイ推し」か、<a href="artists.html">アーティスト一覧</a>の名前のページの「マイ推しに入れる」を押してください。'))
