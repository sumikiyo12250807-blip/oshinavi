# -*- coding: utf-8 -*-
# 11/1 push 前：畳み → 欄 → 画面 → 並び → 枠0 → (reconcile_pia --new) → AIページ・アーティストページ → compact → tmp/x1119/prepush.txt
# --no-rec ＝ぴあを別の係が組み立て中（2本同時に叩かない）・朝の照合は morning_pia が回し済み（そのあとぴあの新着は入れていない）
# index.html を書く間は鍵を持つ
import subprocess, sys, os, io, time, datetime
os.chdir('C:/Users/user/oshinavi')
sys.stdout.reconfigure(encoding='utf-8')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
D = 'tmp/x1121/'
out = io.open(D + 'prepush.txt', 'w', encoding='utf-8')
def run(args, n=6, node=False):
    r = subprocess.run((['node'] if node else [sys.executable]) + args, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    t = (r.stdout + r.stderr).strip().splitlines()
    out.write(f'=== {" ".join(args)[:70]} rc {r.returncode}\n' + '\n'.join(t[-n:]) + '\n'); out.flush()
    return r.returncode
d0 = datetime.date.today()
days = f'{d0.isoformat()},{(d0 + datetime.timedelta(days=1)).isoformat()}'
# 12/27〜 前の晩〜今日に発売した TicketDive・TIGET の枠が締切なしのまま公開に乗るところだった（16枚）＝鍵を取る前に取り直す
#   （売り場を読むのは 17時まで＝夜の push では数えるだけ）
run(['tools/heal_started_others.py'] + (['--apply'] if datetime.datetime.now().hour < 17 else []), 8)
LK = 'tmp/x1112/index.lock'
while True:
    try:
        fd = os.open(LK, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(fd, b'prepush'); os.close(fd); break
    except FileExistsError:
        time.sleep(15)
try:
    run(['tools/fold_parts.py', '--apply'], 3)
    run(['tools/fill_span_from_slots.py', '--apply'], 2)
    run(['tools/fill_slot_pref.py', '--apply'], 2)
    run(['tools/fill_entry_pref.py', '--apply'], 2)
    run(['tools/pref_from_city_word.py', '--apply', '--nolock'], 2)  # 12/12〜 県が空で会場名に1つの県の街の名前（抜き打ち 64358 秋葉原＝会場が2つで読み飛ばしていた）＝夜通しだけでなく push 前にも
    run(['tools/fill_label_pref.py', '--apply'], 2)     # 11/26〜 会期の行の県に、これからの公演の県を足す（抜き打ち 27303）
    run(['tools/fill_venue_from_slots.py', '--apply'], 2)  # 11/17〜 鍵は prepush が持っている＝--lock を付けない（入れ子にしない）
    run(['tools/fix_stale_rep_link.py', '--apply'], 2)  # 11/20〜 大きいリンクが締切の過ぎた枠だけを指す（抜き打ち 44612）
    run(['tools/fix_stale_rep_link.py'], 2)            # 残れば止める
    run(['tools/fix_halfwidth_kana.py', '--apply'], 3)  # 11/30〜 半角カナを全角に（57155 千原ジュニア「ｽｰﾊﾟｰVIP席」・183件）＝ヒールで戻る分も毎回
    run(['tools/fill_genre_keywords.py', '--apply', '--nolock'], 3)  # 12/2〜 公演名でジャンルが決まる分（怪談・ミュージカル・フェス・ディナーショー…）は札のままでもそのジャンルにも出す（すちこ「全部怪談にちゃんとカテゴリ仕分けて」「ジャンル分け全部ちゃんと見て」）
    run(['tools/fix_fany_cast.py', '--apply', '--nolock'], 2)  # 2027-01-02〜 吉本の出演者を売り場のいまの出演者にそろえる（その日の元データがある時だけ・おっちゃんの抜き打ち 74939 から）
    run(['tools/merge_cross_vendor.py', '--apply', '--nolock'], 3)  # 12/2〜 同じ公演の別売り場の2枚を1枚に（確実な1対1だけ・すちこ「同じカードがないか確認するための仕組みをルーチンの中に作って」）
    run(['tools/merge_games.py', '--apply', '--nolock'], 2)  # 2027-01-02〜 同じ対戦・同じ会場で日だけ違う試合を1枚に（すちこ「こんなことが起きない対策を考えて仕組みを作って」）
    run(['tools/merge_games.py'], 2)            # 残れば rc 4
    run(['tools/gate_cross_vendor_dup.py'], 4)  # 12/2〜 迷う組（第1部/第2部・名前の違い）は報告だけ＝夜のお疲れ様で見る
    run(['tools/fold_parts.py', '--check'], 3)
    run(['tools/gate_fields.py'], 2)
    run(['tools/gate_dup_cards.py'], 4)        # 11/29〜 欄が全部同じカード（二重登録）＝出たらあとの id を外す（報告だけ・push は止めない）
    run(['tools/gate_today_started.py'], 4)    # 11/29〜 発売時刻を過ぎたのに締切の無いぴあ・e+ の枠（37764 在日ファンク）
    run(['tools/gate_sweep_missed.py'], 9)    # 12/25〜 ぴあの見直しが抜けた日（便の道具の中からの push は番人が見ていなかった・報告だけ）
    run(['tools/gate_eplus_leftover.py'], 9)    # 2027-01-02〜 e+ の点検で見つかったのに直らず残っている枠（55712＝3週間残った・報告だけ・その日のうちに直す）
    run(['tools/gate_badge_render.py', '--today', days], 4)
    run(['tools/check_order.js'], 4, node=True)
    run(['tools/check_zero_badge.js'], 3, node=True)
    if '--no-rec' not in sys.argv:
        run(['tools/reconcile_pia.py', '--new'], 8)
    run(['tools/build_ai_page.py'], 3)
    run(['tools/gate_artist_pages.py'], 4)
    run(['tools/compact_events.py', '--apply'], 3)
finally:
    os.remove(LK)
io.open(D + 'prepush.done', 'w').write('done')
print(io.open(D + 'prepush.txt', encoding='utf-8').read())
