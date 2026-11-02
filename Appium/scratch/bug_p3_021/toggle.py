import re, sys
xml = open(sys.argv[1], encoding='utf-8').read()
rid = sys.argv[2] if len(sys.argv) > 2 else 'available_constl'
for n in re.findall(r'<node[^>]+>', xml):
    if rid in n:
        def g(a):
            m = re.search(a + r'="([^"]*)"', n); return m.group(1) if m else ''
        b = re.match(r'\[(\d+),(\d+)\]\[(\d+),(\d+)\]', g('bounds'))
        if b:
            x1,y1,x2,y2 = map(int,b.groups())
            print(f"{rid} selected={g('selected')} center={(x1+x2)//2},{(y1+y2)//2} bounds={g('bounds')}")
