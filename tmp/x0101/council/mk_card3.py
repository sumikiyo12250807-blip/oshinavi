# すちこの指定の並び：マイ推し＝券の上に長いボタン／友だちに送る・カレンダーに予定を入れる＝ホテルの上（1回だけ回す）
import io
def sub(p, pairs):
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:60], s.count(a)); s = s.replace(a, b)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
sub('js/oshi.js', [
    ('".os-card{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr));gap:7px;margin:12px 10px 8px}.os-card [hidden]{display:none}', '".event-card .ticket-section{padding-bottom:4px}.os-card{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:9px;margin:8px 8px 10px}.event-card .os-my{display:block;width:calc(100% - 16px);margin:10px 8px 2px;min-height:48px;font-size:15px}.event-card .os-my[hidden]{display:none}@media (min-width:700px){.os-card,.event-card .os-my{max-width:600px;margin-left:auto;margin-right:auto}}'),
    ('var b = card.querySelector(".os-card .os-b"); if', 'var b = card.querySelector(".os-my"); if'),
    ('b.textContent = on ? "♥ マイ推し" : "♡ マイ推し";', 'b.textContent = on ? "♥ マイ推しに入っています" : "♡ マイ推しに入れる";'),
    ('foot = card.querySelector(".card-footer"); if (!ev || !foot) return;', 'sec = card.querySelector(".ticket-section"); if (!ev || !sec) return;'),
    ('m = el("button", "os-b", "♡ マイ推し")', 'm = el("button", "os-b os-my", "♡ マイ推しに入れる")'),
    ('"カレンダー");\n', '"カレンダーに予定を入れる");\n'),
    ('bar.appendChild(m); bar.appendChild(s);', 'bar.appendChild(s);'),
    ('      card.insertBefore(bar, foot); mark(card);', '      card.insertBefore(m, sec); card.insertBefore(bar, sec.nextSibling); mark(card);   /* すちこ：マイ推しは券の上に長く・ほかの2つはホテルの上 */'),
    ('券の下へボタンを3つ足す', 'ボタンを3つ足す'),
])
sub('my.html', [('カードの「♡ マイ推し」か', 'カードの「♡ マイ推しに入れる」か')])
sub('tmp/x0101/council/test_card.py', [("'.os-card .os-b[hidden]'", "'.os-my[hidden]'"), ("c.scrollIntoView({block:'center'})", "c.scrollIntoView({block:'center'});if(i=='a')d.querySelector('.os-my').click()"), ("if(i=='b')c.querySelector('.os-b.c').click()", "")])
