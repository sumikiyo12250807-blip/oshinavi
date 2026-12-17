# 12/17 22時台：昼のぴあの見直しの照合し直しの STALE のうち「同じ回のもっと新しい締切の枠がある＝古い枠」だけを外す
#   767 吉田兄弟 東京 12/26：〜12/23（まとめの URL・古い）を外す＝同じ回の〜12/25（eventCd 2636797）が残る
#   3629 時をかける少女展 大阪：〜1/4 15:00（古い会期）を外す＝〜1/11 15:00 が残る（ぴあの買える枠はこちら1つ）
import io, re, json, shutil
P = r"C:\Users\user\oshinavi\index.html"
FIX = {767: "一般発売（東京 12/26公演）〜12/23 23:59", 3629: "一般発売（大阪 10/28〜R9年 1/4公演）〜1/4 15:00"}
KEEP = {767: "一般発売（東京 12/26公演）〜12/25 23:59", 3629: "一般発売（大阪 10/28〜R9年 1/11公演）〜1/11 15:00"}
s = io.open(P, encoding="utf-8", newline="").read()
base = s.find("  const EVENTS = [")
assert base > 0
for eid, ty in FIX.items():
    m = re.compile(r'\{\s*"id":\s*%d,' % eid).search(s, base)
    assert m, eid
    i, depth, instr, esc = m.start(), 0, False, False
    j = i
    while True:
        c = s[j]
        if instr:
            if esc: esc = False
            elif c == "\\": esc = True
            elif c == '"': instr = False
        else:
            if c == '"': instr = True
            elif c == "{": depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0: break
        j += 1
    span = s[i:j + 1]
    e = json.loads(span)
    before = [t["type"] for t in e["tickets"]]
    assert before.count(ty) == 1 and KEEP[eid] in before, (eid, before.count(ty))
    tm = re.compile(r'\{\s*"type":\s*%s[^{}]*\}' % re.escape(json.dumps(ty, ensure_ascii=False))).search(span)
    assert tm
    a, b = tm.start(), tm.end()
    after = re.match(r',\s*', span[b:])
    if after:
        b += after.end()
    else:
        pre = re.search(r',\s*$', span[:a])
        a = pre.start()
    new = span[:a] + span[b:]
    e2 = json.loads(new)
    assert [t["type"] for t in e2["tickets"]] == [x for x in before if x != ty], eid
    s = s[:i] + new + s[j + 1:]
    print(eid, "外した：", ty, "／残り", len(e2["tickets"]), "枠")
shutil.copy(P, P + ".bak_1217_stale22")
io.open(P, "w", encoding="utf-8", newline="").write(s)
print("ok")
