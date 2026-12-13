# -*- coding: utf-8 -*-
# 12/17 まとめ2本の曲を落とす（すちこ OK 12/13「いいよ」・お笑い 2a777c8f／J-POP 4fa84f85）
import urllib.request, shutil, os, sys
sys.stdout.reconfigure(encoding='utf-8')
J = [
 ('C:/Users/user/oshinavi/tmp/video/matome1217o/song.mp3', 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/2a777c8f-4dac-4e7d-aa06-b40053d390e1_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27%25E3%2581%258A%25E3%2581%2597%25E3%2581%25AA%25E3%2581%25B3%252012%25E6%259C%258817%25E6%2597%25A5%2520%25E3%2581%258A%25E7%25AC%2591%25E3%2581%2584.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=3zM8uxou2sD2px23UoqqNBFRBD0%3D&Expires=1797133828'),
 ('C:/Users/user/oshinavi/tmp/video/matome1217p/song.mp3', 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/4fa84f85-9e79-463f-a1e0-e1d5730c221c_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27%25E3%2581%258A%25E3%2581%2597%25E3%2581%25AA%25E3%2581%25B3%252012%25E6%259C%258817%25E6%2597%25A5%2520J-POP%25E3%2581%25A8%25E3%2582%25A2%25E3%2582%25A4%25E3%2583%2589%25E3%2583%25AB.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=izWz5VQG4CfMpeHI05u4ocJAVeQ%3D&Expires=1797133837'),
]
for path, url in J:
    with urllib.request.urlopen(url, timeout=120) as r, open(path, 'wb') as f:
        shutil.copyfileobj(r, f)
    shutil.copy(path, 'C:/Users/user/oshinavi/tmp/x1213/vid/' + ('song_owarai_1217.mp3' if '1217o' in path else 'song_jpop_1217.mp3'))
    print(path, os.path.getsize(path))
