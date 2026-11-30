import re, sys
x = open(sys.argv[1], encoding='utf-8').read()
for n in re.findall(r'<node[^>]+>', x):
    def g(attr):
        m = re.search(attr + r'="([^"]*)"', n)
        return m.group(1) if m else ''
    t = g('text'); rid = g('resource-id').split('/')[-1]; cls = g('class').split('.')[-1]
    clk = g('clickable'); desc = g('content-desc'); b = g('bounds')
    if t or rid or (desc and clk == 'true'):
        label = t or desc
        print(f"{label[:30]:30} | {rid[:26]:26} | {cls[:14]:14} | clk={clk:5} | {b}")
