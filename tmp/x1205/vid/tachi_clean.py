# -*- coding: utf-8 -*-
# 試し用のフォルダ（try1209o・try1209p）を片付ける
import shutil
for n in ('try1209o', 'try1209p'):
    shutil.rmtree('C:/Users/user/oshinavi/tmp/video/' + n, ignore_errors=True)
