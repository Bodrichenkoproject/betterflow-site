"""Bundle site CSS + tools/fixes.css into a new content-hashed file and repoint all pages."""
import hashlib, os, re, sys, glob
SITE=sys.argv[1]; BASE='16k1rcendwkf-.css'
d=os.path.join(SITE,'_next/static/chunks')
base=open(os.path.join(d,BASE)).read()
fix=open(os.path.join(os.path.dirname(__file__),'fixes.css')).read()
css=base+'\n'+fix
h=hashlib.sha1(css.encode()).hexdigest()[:10]
new=f'bf-{h}.css'
for f in glob.glob(os.path.join(d,'bf-*.css')): os.remove(f)
open(os.path.join(d,new),'w').write(css)
pat=re.compile(r'(16k1rcendwkf-|bf-[0-9a-f]{10})\.css')
n=0
for root,_,files in os.walk(SITE):
  for fn in files:
    if fn.endswith(('.html','.txt')):
      p=os.path.join(root,fn); s=open(p,encoding='utf-8').read()
      t=pat.sub(new,s)
      if t!=s: open(p,'w',encoding='utf-8').write(t); n+=1
print(new,n)
