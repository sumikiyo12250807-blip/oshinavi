import urllib.request, pathlib, sys
sys.stdout.reconfigure(encoding='utf-8')
D = pathlib.Path('C:/Users/user/oshinavi/tmp/x1212/vid')
U = {
 'song_owarai_1216.mp3': 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/a159fb1c-13ca-4fdb-b9ea-ce395a0544cc_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27%25E3%2581%258A%25E3%2581%2597%25E3%2581%25AA%25E3%2581%25B3%252012%25E6%259C%258816%25E6%2597%25A5%2520%25E3%2581%258A%25E7%25AC%2591%25E3%2581%2584.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=Kj124HGdI57BG73iDbQ304zKyoA%3D&Expires=1797032390',
 'song_jpop_1216.mp3': 'https://suno-data-uploads.s3.amazonaws.com/studio/uploads/039debfc-fc1a-4ed7-aa6a-30e2e7530517_paid_wm.mp3?response-content-type=audio%2Fmpeg&response-content-disposition=attachment%3B%20filename%2A%3DUTF-8%27%27%25E3%2581%258A%25E3%2581%2597%25E3%2581%25AA%25E3%2581%25B3%252012%25E6%259C%258816%25E6%2597%25A5%2520J-POP.mp3&AWSAccessKeyId=AKIA2V4GXGDKLZ43MUG7&Signature=sMBBXHlTKn%2B0mdq0GcYexg6Dkw0%3D&Expires=1797032399',
}
for name, u in U.items():
    b = urllib.request.urlopen(u, timeout=60).read()
    (D / name).write_bytes(b)
    print(name, len(b))
