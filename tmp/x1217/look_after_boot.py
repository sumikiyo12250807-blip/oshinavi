import os, datetime, subprocess
R = r"C:\Users\user\oshinavi"
print("いま", datetime.datetime.now().strftime("%m/%d %H:%M"))
for p in [r"tmp\x1112\index.lock", r".git\index.lock"]:
    print(p, "あり" if os.path.exists(os.path.join(R, p)) else "なし")
for p in [r"tmp\x1217\tour_add17.txt", r"tmp\x1217\night_chain17.txt"]:
    f = os.path.join(R, p)
    if os.path.exists(f):
        with open(f, encoding="utf-8", errors="replace") as h:
            lines = h.read().splitlines()
        print("==", p, "更新", datetime.datetime.fromtimestamp(os.path.getmtime(f)).strftime("%m/%d %H:%M"))
        for l in lines[-5:]:
            print("  ", l)
    else:
        print("==", p, "なし")
out = subprocess.run(["wmic", "process", "where", "name='python.exe'", "get", "CommandLine"], capture_output=True, text=True, errors="replace").stdout
print("== 動いている python")
for l in out.splitlines():
    if "tmp" in l or "tools" in l:
        print("  ", l.strip()[:160])
