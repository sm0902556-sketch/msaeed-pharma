# أيقونة M saeed Pharma — المبرمج محمد سعيد 01123840671
import sys
from PIL import Image, ImageDraw
def icon(size):
    B=1024;bg=Image.new('RGBA',(B,B),(0,0,0,0));g=Image.new('RGBA',(B,B));p=g.load()
    for y in range(B):
        for x in range(0,B):
            t=(x+y)/(2*B);p[x,y]=(int(15+(11-15)*t),int(118+(59-118)*t),int(110+(74-110)*t),255)
    m=Image.new('L',(B,B),0);ImageDraw.Draw(m).rounded_rectangle((0,0,B-1,B-1),230,fill=255);bg.paste(g,(0,0),m)
    c=Image.new('RGBA',(B,B),(0,0,0,0));d=ImageDraw.Draw(c);d.rounded_rectangle((190,360,834,664),152,fill=(255,255,255,255));h=Image.new('RGBA',(B,B),(0,0,0,0));ImageDraw.Draw(h).rounded_rectangle((190,360,834,664),152,fill=(245,158,11,255));c.paste(h.crop((512,0,B,B)),(512,0),h.crop((512,0,B,B)))
    c=c.rotate(38,Image.BICUBIC);bg.alpha_composite(c);return bg.resize((size,size),Image.LANCZOS)
if __name__=='__main__':
    o,s=sys.argv[1],int(sys.argv[2]);i=icon(s)
    i.save(o,sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)]) if o.endswith('.ico') else i.save(o)
