import requests
import re

r = requests.get('http://127.0.0.1:5050/bugs/BUG-013')
print('Status:', r.status_code)
imgs = re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'"]', r.text)
print('Title found in page:', bool(re.search(r'Duplicate vehicle registration', r.text)))
print('Total images rendered:', len(imgs))
for img in imgs[:10]:
    print('  Image:', img)
