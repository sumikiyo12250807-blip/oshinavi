# 取ってきたページの写しと記事本文・抜き書きを tmp\x1203\fc\ の中だけ消す（N.json・N_seen.txt・n_list.tsv・n_done.txt は残す）
import glob, os
D = r"C:\Users\user\oshinavi\tmp\x1203\fc"
keep = {"N.json", "N_seen.txt", "n_list.tsv", "n_done.txt", "brief_N.md"}
pats = ["raw_*", "n_arts.jsonl", "n_hits.txt", "n_lisa.txt", "n_stb*.txt", "n_idx.txt", "n_idx_head.txt"]
gone = []
for p in pats:
    for f in glob.glob(os.path.join(D, p)):
        if os.path.basename(f) in keep: continue
        os.remove(f); gone.append(os.path.basename(f))
print(len(gone))
print(sorted(os.listdir(D)))
