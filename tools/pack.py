"""Keeps index.html light. Phones skip the link preview when a page is over 1 MB, so the artwork lives in pics.js.
     python3 tools/pack.py            refresh the ?v= on pics.js after changing any picture
     python3 tools/pack.py out.html   write the whole game as one file, artwork included"""
import hashlib,os,re,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
s=open('index.html').read(); p=open('pics.js').read(); tag=re.compile(r'<script src="pics\.js[^"]*"></script>'); assert len(tag.findall(s))==1
if len(sys.argv)>1: open(sys.argv[1],'w').write(tag.sub(lambda m:'<script>'+p+'</script>',s))
else: open('index.html','w').write(tag.sub(f'<script src="pics.js?v={hashlib.md5(p.encode()).hexdigest()[:8]}"></script>',s))
size=os.path.getsize('index.html'); print('index.html',size//1000,'KB'); assert size<900_000,'index.html is too big for link previews'
