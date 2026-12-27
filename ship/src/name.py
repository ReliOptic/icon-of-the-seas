import urllib.request,re
from PIL import Image, ImageDraw, ImageFont
def font(fam,style,wt,fn):
    u=f'https://fonts.googleapis.com/css2?family={fam}:ital,wght@{style},{wt}'; css=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/4.0'})).read().decode(); f=re.search(r'url\((https://[^)]+)\)',css).group(1); open(fn,'wb').write(urllib.request.urlopen(f).read())
font('EB+Garamond',1,500,'../tex/gi.ttf'); font('EB+Garamond',0,500,'../tex/g.ttf')
def make(big1,rest1,big2,rest2,out):
    W,H=4700,860; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); G=lambda s,f='gi':ImageFont.truetype(f'../tex/{f}.ttf',s)
    B=G(980); M=G(660); S_=G(262,'g'); base=730
    x=60
    def t(txt,f,x,b,tr=0):
        for ch in txt: d.text((x,b),ch,font=f,fill=255,anchor='ls'); x+=d.textlength(ch,font=f)+tr
        return x
    x=t(big1,B,x,base+60)-30; x=t(rest1,M,x,base-40,4)+90
    w=d.textlength('THE',font=S_); d.text((x+w/2,base-265),'OF',font=S_,fill=255,anchor='ms'); d.text((x+w/2,base-50),'THE',font=S_,fill=255,anchor='ms'); x+=w+90
    x=t(big2,B,x,base+60)-20; x=t(rest2,M,x,base-40,4); print(x)
    bb=im.getbbox(); im=im.crop((bb[0]-6,bb[1]-6,bb[2]+6,bb[3]+6)).resize((2048,332),1); im.save(out)
make('I','CON','S','EAS','../tex/name.png')
