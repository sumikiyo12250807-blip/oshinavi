# -*- coding: utf-8 -*-
# 12/3 抜き打ち 57739＝寄付の券種を枠にしない直し → 組み立て・番人の自己テスト → TicketDive の登録済み全件を番人に通す
import io, os, subprocess, sys
os.chdir('C:/Users/user/oshinavi')
env = dict(os.environ, PYTHONIOENCODING='utf-8')
o = io.open('tmp/x1203/spot/td_chain.txt', 'w', encoding='utf-8')
def run(args):
    r = subprocess.run([sys.executable] + args, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env)
    o.write('$ %s\nrc %d\n%s\n%s\n' % (' '.join(args), r.returncode, r.stdout[-2500:], r.stderr[-1500:])); o.flush()
    return r.returncode
run(['tools/build_ticketdive_entries.py', '--selftest'])
run(['tools/gate_ticketdive_slots.py', '--selftest'])
run(['tools/gate_ticketdive_slots.py', '--report', 'tmp/x1203/spot/gate_td_report.txt'])
o.close()
print('done')
