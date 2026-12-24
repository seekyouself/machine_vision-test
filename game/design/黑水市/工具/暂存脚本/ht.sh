cd /tmp/claude-0/s/546979038065/scratchpad; export PYTHONUNBUFFERED=1 PYTHONPATH=deps/numpy:deps/img:deps/geo; timeout 100 venv/bin/python src/headtest.py 2>&1 | grep "Error" ; venv/bin/python -c "
from PIL import Image
o=Image.new('RGB',(1560,560))
for i,n in enumerate('abc'): o.paste(Image.open(f'out/p/ht_{n}.jpg'),(520*i,0))
o.save('out/p/ht.jpg')"
