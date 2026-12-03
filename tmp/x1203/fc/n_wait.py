import time
P = r"C:\Users\user\AppData\Local\Temp\claude\ac08c5b2b244d5f8\969767a3-b6e9-4fa9-815c-25e34f3e6564\tasks\b8ueh5dov.output"
for _ in range(150):
    if "end" in open(P, encoding="utf-8").read():
        break
    time.sleep(2)
print(open(P, encoding="utf-8").read())
