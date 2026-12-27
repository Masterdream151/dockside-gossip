import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys
from PIL import Image
names=sys.argv[3:]; n=int(sys.argv[2]); W=230
r=(len(names)+n-1)//n; s=Image.new('RGB',(W*n,W*r),'#F2E4C8')
for i,k in enumerate(names):
    a=Image.open(HERE+f'/renders/{k}.png').convert('RGBA'); a.thumbnail((W,W),Image.LANCZOS); s.paste(a,(i%n*W+(W-a.width)//2,i//n*W),a)
s.save(sys.argv[1])
