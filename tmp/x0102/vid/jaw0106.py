# あごの所を3倍に大きくして目盛りを付ける：python jaw0106.py 名前:x:y …（1/6 クジラ）
s = open('C:/Users/user/oshinavi/tmp/x0101/vid/jaw0105.py', encoding='utf-8').read()
s = s.replace("{'o': 'jubako_owarai_0105_', 'p': 'nenga_jpop_0105_'}[sys.argv[1]]", "'whale_owarai_0106_'").replace('sys.argv[2:]', 'sys.argv[1:]').replace('x0101/vid', 'x0102/vid')
exec(compile(s, 'jaw', 'exec'))
