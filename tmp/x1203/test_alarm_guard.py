# -*- coding: utf-8 -*-
import subprocess, sys
r = subprocess.run([sys.executable, 'C:/Users/user/oshinavi/.claude/hooks/alarm_guard.py'], input='{}', capture_output=True, text=True, encoding='utf-8')
print('rc', r.returncode, r.stderr)
