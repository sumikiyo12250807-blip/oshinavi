# -*- coding: utf-8 -*-
# 12/18 まとめ2本の曲を落とす（すちこ 12/14 朝「演歌は1曲目・ジャズは2曲目」＝お笑い 25442618／J-POP 9ffc8b39）
import urllib.request, shutil, os, sys
sys.stdout.reconfigure(encoding='utf-8')
J = [
 ('C:/Users/user/oshinavi/tmp/video/matome1218o/song.mp3', 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/25442618-dfbe-4b57-b5f3-6206dc08404f_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27%25E3%2581%258A%25E3%2581%2597%25E3%2581%25AA%25E3%2581%25B3%252012%25E6%259C%258818%25E6%2597%25A5%2520%25E3%2581%258A%25E7%25AC%2591%25E3%2581%2584.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=mHcWqJNPqYFXv3nk6Z39aYm74nI%3D&Expires=1797204301', 'song_owarai_1218.mp3'),
 ('C:/Users/user/oshinavi/tmp/video/matome1218p/song.mp3', 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/9ffc8b39-2a31-4bb4-85cf-dd99f8e30527_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27%25E3%2581%258A%25E3%2581%2597%25E3%2581%25AA%25E3%2581%25B3%252012%25E6%259C%258818%25E6%2597%25A5%2520J-POP.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=JNWPnwzfys%2FonZfl6Fu6PkCKB9Q%3D&Expires=1797204305', 'song_jpop_1218.mp3'),
]
for path, url, name in J:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with urllib.request.urlopen(url, timeout=120) as r, open(path, 'wb') as f:
        shutil.copyfileobj(r, f)
    shutil.copy(path, 'C:/Users/user/oshinavi/tmp/x1214/vid/' + name)
    print(path, os.path.getsize(path))
