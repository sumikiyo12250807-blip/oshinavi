from PIL import Image
im = Image.open('C:/Users/user/Downloads/bg_ochan_1216_jpop.png').convert('RGB')
im.crop((0, 180, 420, 320)).resize((840, 280)).save('C:/Users/user/oshinavi/tmp/x1212/vid/flag_crop.png')
print(im.size)
