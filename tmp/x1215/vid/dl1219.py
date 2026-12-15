import os, urllib.request
J = {
 'tmp/video/matome1219o/song.mp3': 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/4305dfb9-4567-4d53-b735-719ce8a81471_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%2712%25E6%259C%258819%25E6%2597%25A5%25E7%2599%25BA%25E5%25A3%25B2%2520%25E3%2581%258A%25E7%25AC%2591%25E3%2581%2584%25E3%2581%25A8%25E8%2590%25BD%25E8%25AA%259E%25E3%2581%25AE%25E3%2583%2581%25E3%2582%25B1%25E3%2583%2583%25E3%2583%2588.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=g5xV57tcZ7sNRc0QA0tuyjDksbM%3D&Expires=1797288361',
 'tmp/video/matome1219p/song.mp3': 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/f5477e53-3944-4c23-b73d-6c3aa67c73ce_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%2712%25E6%259C%258819%25E6%2597%25A5%25E7%2599%25BA%25E5%25A3%25B2%2520J-POP%25E3%2581%25AE%25E3%2583%2581%25E3%2582%25B1%25E3%2583%2583%25E3%2583%2588.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=OkEfhbQC3gGWJPIvrOY3gfPzFV0%3D&Expires=1797288368',
}
for p, u in J.items():
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with urllib.request.urlopen(u, timeout=120) as r:
        b = r.read()
    open(p, 'wb').write(b)
    print(p, len(b))
