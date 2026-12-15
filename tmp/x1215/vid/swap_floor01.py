import os
D = 'C:/Users/user/Downloads/'
os.replace(D + 'floor_1219_01.png', D + 'floor_1219_01_old.png.bak')
os.replace(D + 'floor_1219_01 (1).png', D + 'floor_1219_01.png')
print('ok')
