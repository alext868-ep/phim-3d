# sinh hoa tiet ao / quan / giay / da
import numpy as np, io, functools
from PIL import Image, ImageDraw, ImageFilter
W=H=2048; yy,xx=np.mgrid[0:H,0:W]
def blur(x,r):
    x=np.asarray(x,float)
    for ax in (0,1,0,1):
        p=np.pad(x,[(r+1,r) if k==ax else (0,0) for k in (0,1)],mode='edge'); c=p.cumsum(ax); n=x.shape[ax]
        x=(np.take(c,range(2*r+1,2*r+1+n),ax)-np.take(c,range(n),ax))/(2*r+1)
    return x
@functools.lru_cache(1)
def goc():
    try: z=np.load('goc.npz'); return z['d'],z['low'],z['A']
    except Exception: r=_goc(); np.savez('goc.npz',d=r[0],low=r[1],A=r[2]); return r
def _goc():
    a=np.asarray(Image.open('tex/ao1.png').convert('RGBA')).astype(float); L=a[...,:3].mean(-1); A=a[...,3].copy(); m=A>128
    w=blur(m*1.,40)+1e-3; low=blur(np.where(m,L,0),40)/w; d=L-low
    belt=(yy>1000)&(yy<1190)&(xx>390)&(xx<1660)
    return np.where(belt,0,np.clip(d*1.6,-45,14)),low,A
@functools.lru_cache(1)
def co_ring():
    A=goc()[2]; c=(slice(380,800),slice(850,1200)); h=Image.fromarray(((A<128)&(yy>424)&(yy<720)&(xx>930)&(xx<1120))[c].astype('uint8')*255); r=[]
    for k in (37,43): z=np.zeros((H,W),bool); z[c]=np.asarray(h.filter(ImageFilter.MaxFilter(k)))>0; r.append(z)
    return r
TRAI=[(899,424),(963,424),(966,450),(964,490),(968,530),(975,560),(1001,650),(1024,702),(980,775),(935,695),(912,610),(898,545),(889,485)]
CHEO=[(1088,424),(1147,424),(1158,485),(1153,530),(1130,610),(1110,695),(1060,780),(1040,835),(982,935),(930,1020),(895,1050),(845,1080),(800,1165),(749,1294),(672,1253),(720,1150),(765,1055),(830,1018),(880,950),(935,850),(980,775),(1024,702),(1060,610),(1073,560),(1082,500),(1080,450)]
MEP=[(749,1290),(757,1400),(764,1560),(770,1700),(774,2048),(838,2048),(832,1700),(826,1560),(818,1400),(800,1180)]
def mask(poly):
    i=Image.new('L',(W,H)); ImageDraw.Draw(i).polygon(poly,fill=255); return np.asarray(i)>128
def rgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
@functools.lru_cache(8)
def hoavan(kind='cuon'):
    """o hoa van lap 128x128, 0..1"""
    S=512; i=Image.new('L',(S,S)); d=ImageDraw.Draw(i)
    def xoan(cx,cy,R,s,t0=0,w=13):
        pts=[(cx+s*R*(1-t/3.2)*np.cos(t*np.pi*1.05+t0),cy+R*(1-t/3.2)*np.sin(t*np.pi*1.05+t0)) for t in np.linspace(0,3,60)]
        d.line(pts,fill=255,width=w,joint='curve')
    if kind=='cuon':
        for dx in (-S,0,S):
            for x0,sg in ((0,1),(S//2,-1)):
                xoan(dx+x0+128,256+sg*50,105,1,0 if sg>0 else np.pi); d.line([(dx+x0+x,256+sg*-100*np.sin(x/256*np.pi)*.9) for x in range(0,257,8)],fill=255,width=12,joint='curve')
                d.ellipse([dx+x0+20,256-sg*150-16,dx+x0+52,256-sg*150+16],fill=255)
    if kind=='may':
        for x0,y0 in ((128,128),(384,384)):
            for a,b,r in ((-62,10,46),(0,-22,60),(62,10,46)): xoan(x0+a,y0+b,r,1 if a<=0 else -1,np.pi*.3,11)
            d.line([(x0-130,y0+62),(x0+130,y0+62)],fill=255,width=11)
    if kind=='hoa':
        for x0,y0 in ((128,128),(384,384)):
            for k in range(5):
                t=k*2*np.pi/5; d.ellipse([x0+44*np.cos(t)-32,y0+44*np.sin(t)-32,x0+44*np.cos(t)+32,y0+44*np.sin(t)+32],outline=255,width=10)
            d.ellipse([x0-15,y0-15,x0+15,y0+15],fill=255)
    if kind=='ret':  # ret nghin chan uon luon (Huyen Dao Tong)
        f=lambda x:256+95*np.sin(x/S*2*np.pi); X=np.arange(0,S+1,32); d.line([(x,f(x)) for x in range(-16,S+17,8)],fill=255,width=20,joint='curve')
        for x in X:
            t=np.array([1,95*2*np.pi/S*np.cos(x/S*2*np.pi)]); t/=np.linalg.norm(t); n=np.array([-t[1],t[0]]); c=np.array([x,f(x)]); d.ellipse([*(c-17),*(c+17)],fill=255)
            for g in(-1,1): d.line([tuple(c),tuple(c+g*n*40-t*8),tuple(c+g*n*62-t*26)],fill=255,width=8)
    return np.asarray(i.resize((128,128),Image.LANCZOS))/255.
def lat(kind,u,v,s=1.):  # lay mau hoa van theo toa do (u,v)
    t=hoavan(kind); return t[(v/s).astype(int)%128,(u/s).astype(int)%128]
def den(o,m,c,d=None):
    c=np.asarray(c,float); o[m,:3]=np.clip(c+(d[m][:,None] if d is not None else 0),0,255)
def vien(m,r):
    k=Image.fromarray((m*255).astype('uint8')); return m&~(np.asarray(k.filter(ImageFilter.MinFilter(2*r+1)))>128)
def ao(mau,lot='#e8dec8',co=None,co_hv=None,hv_mau=None,gau=None,gau_hv=None,gau_rong=70,tay_rong=90,lai=2048,tay_cat=0,tay_gap=None,dai='#54403a',dai_kieu='thuong',
       dai_tua=True,tap_de=None,ngoc=None,va=(),rach=0,mau_tay=None,nen_hv=None,nen_mau=None,mep=True,bui=0,mau_vat=None,chi=None,vet_mau=False,the_bai=False,tui=None,seed=1):
    """ao giao linh. co/gau = mau vien; *_hv = ten hoa van; lai = y cat gau ao; tay_cat = cat tay ao (px); tap_de = mau tap de"""
    rng=np.random.default_rng(seed); d,low,A=goc(); A=A.copy(); o=np.zeros((H,W,4)); b=rgb(mau)
    lum=b.mean()/255; dd=d*(.55+.45*(1-lum)) if lum>.7 else d*max(.55,min(1,lum*1.8))
    fold=1-.05*np.clip((130-low)/60,0,1); o[...,:3]=np.clip(b*fold[...,None]+dd[...,None],0,255)
    # nep vai doc than duoi
    k=(np.sin(xx/37+1.3*np.sin(yy/260))*np.clip((yy-1180)/500,0,1)); o[...,:3]*=(1-.045*np.clip(k,0,1)*(yy>1180))[...,None]
    if nen_hv:
        t=lat(nen_hv,xx,yy,1.5)*(yy>0); c=rgb(nen_mau); al=(t*.5)[...,None]; o[...,:3]=o[...,:3]*(1-al)+c*al
    if mau_tay: m=yy<424; den(o,m,rgb(mau_tay),dd)
    th=yy>424
    hc=rgb(hv_mau) if hv_mau else None
    def hv(m,kind,u,v,s=1.):
        if kind and hc is not None: t=(lat(kind,u,v,s)*m)[...,None]; o[...,:3]=o[...,:3]*(1-t)+hc*t
    # vien gau ao + tay ao
    if gau:
        g=rgb(gau); m=(yy>lai-gau_rong)&th; den(o,m,g,dd*.6); hv(m,gau_hv,xx,(yy-(lai-gau_rong))*128/gau_rong*1.,1.)
        o[(np.abs(yy-(lai-gau_rong))<3)&th,:3]=g*.72
        for xr,u in ((xx-tay_cat,0),(W-1-tay_cat-xx,1)):
            m=(xr>=0)&(xr<tay_rong)&(yy<424); den(o,m,g,dd*.5); hv(m,gau_hv,yy,xr*128/tay_rong,1.); o[(np.abs(xr-tay_rong)<3)&(yy<424),:3]=g*.72
        if mep: 
            m=mask(MEP); den(o,m,g,dd*.5); hv(m,gau_hv,yy,(xx-760)*128/70,1.); o[vien(m,2),:3]=g*.7
    if tay_gap:
        for xr in (xx-tay_cat,W-1-tay_cat-xx):
            m=(xr>=0)&(xr<100)&(yy<424); den(o,m,rgb(tay_gap),dd*.4); o[((np.abs(xr-100)<3)|(np.abs(xr-52)<2)|(xr<4))&(xr>=0)&(yy<424),:3]=rgb(tay_gap)*.6
    if co:
        c=rgb(co)
        for poly,ang in ((TRAI,90),(CHEO,-58)):
            m=mask(poly); den(o,m,c,dd*.4); r=np.radians(ang); u=xx*np.cos(r)+yy*np.sin(r); v=-xx*np.sin(r)+yy*np.cos(r)
            hv(m,co_hv,u,v,.62); o[vien(m,2),:3]=c*.6
    # co lot
    r1,r2=co_ring()
    body=(A>128)&th; o[r2&~r1&body,:3]=rgb(lot)*.5; o[r1&body,:3]=rgb(lot)
    im=Image.fromarray(np.dstack([o[...,:3],A]).astype('uint8'),'RGBA'); dr=ImageDraw.Draw(im); T=lambda c,k=1: tuple(int(min(255,v*k)) for v in rgb(c))+(255,)
    for x,y,s in va:
        c=tuple(int(v) for v in b*.84); q=[(x,y),(x+s,y+6),(x+s-5,y+s),(x-6,y+s-8)]
        dr.polygon(q,fill=tuple(min(255,v) for v in c)+(255,)); 
        for p0,p1 in zip(q,q[1:]+q[:1]):
            n=max(2,int(np.hypot(p1[0]-p0[0],p1[1]-p0[1])//14))
            for t in range(n): a0=t/n; a1=(t+.55)/n; dr.line([(p0[0]+(p1[0]-p0[0])*a0,p0[1]+(p1[1]-p0[1])*a0),(p0[0]+(p1[0]-p0[0])*a1,p0[1]+(p1[1]-p0[1])*a1)],fill=tuple(int(v*.5) for v in b)+(255,),width=4)
    if tap_de:
        q=[(770,1185),(1290,1185),(1345,lai-110),(720,lai-110)]; dr.polygon(q,fill=T(tap_de)); dr.line(q+q[:1],fill=T(tap_de,.55),width=6)
        for x in range(800,1290,62): dr.line([(x,1200),(x+int((x-1030)*.14),lai-130)],fill=T(tap_de,.88),width=7)
        dr.rounded_rectangle([900,1330,1160,1470],14,outline=T(tap_de,.6),width=5)
    if dai_tua:
        for poly in ([(940,1130),(992,1130),(1000,1440),(930,1456)],[(1000,1130),(1050,1130),(1074,1405),(1010,1420)]):
            dr.polygon(poly,fill=T(dai)); dr.line(poly+[poly[0]],fill=T(dai,.55),width=5); cx=sum(p[0] for p in poly)/4; dr.line([(cx,1150),(cx+4,1410)],fill=T(dai,.78),width=4)
    if ngoc:
        x=1255; dr.line([(x,1150),(x,1265)],fill=T('#a8925a'),width=7)
        for y in (1240,1375): dr.ellipse([x-11,y-11,x+11,y+11],fill=T(ngoc,1.1),outline=T(ngoc,.5),width=3)
        dr.ellipse([x-36,1262,x+36,1356],fill=T(ngoc),outline=T(ngoc,.5),width=5); dr.ellipse([x-13,1290,x+13,1328],fill=T(mau),outline=T(ngoc,.5),width=4)
        dr.polygon([(x-10,1386),(x+10,1386),(x+17,1560),(x-17,1560)],fill=T('#cdbb86'),outline=T('#8f7b46'))
        for k in (-8,0,8): dr.line([(x+k//2,1392),(x+k,1556)],fill=T('#a8925a'),width=2)
    if tui:   # tui tru vat deo hong: than bau, mieng that day
        x,c=1290,T(tui); dr.line([(x,1150),(x,1235)],fill=T('#5a4630'),width=8); dr.polygon([(x-26,1222),(x+26,1222),(x+14,1262),(x-14,1262)],fill=T(tui,.9),outline=T(tui,.45)); dr.ellipse([x-56,1250,x+56,1385],fill=c,outline=T(tui,.45),width=6)
        dr.line([(x-17,1260),(x+17,1260)],fill=T('#c9b27a'),width=10)
        for k in (-26,0,26): dr.line([(x+k//3,1272),(x+k,1352)],fill=T(tui,.78),width=5)
    if the_bai:
        x=800; dr.line([(x,1150),(x,1230)],fill=T('#5a4630'),width=7); dr.rounded_rectangle([x-34,1226,x+34,1350],9,fill=T('#a97b45'),outline=T('#5a3f20'),width=5)
        for y in (1256,1282,1308): dr.line([(x-14,y),(x+14,y)],fill=T('#5a3f20'),width=5); dr.line([(x,1250),(x,1318)],fill=T('#5a3f20'),width=5)
    o=np.asarray(im).copy(); hem=np.full(W,float(lai))
    if rach:
        for _ in range(int(26*rach)): x0,wd,h=rng.integers(400,1650),rng.integers(14,34),rng.integers(40,int(90+260*rach)); hem=np.minimum(hem,lai-np.clip(1-np.abs(np.arange(W)-x0)/wd,0,1)*h)
        im=Image.fromarray(o,'RGBA'); dr=ImageDraw.Draw(im)
        for _ in range(int(16*rach)):
            x,y=rng.integers(430,1620),rng.integers(560,1500); l=rng.integers(40,110); a=rng.uniform(-.6,.6)
            if 940<x<1110 and y<800 : continue
            q=[(x,y),(x+l*.5+8*a,y+l*.18*a-9),(x+l,y+l*a),(x+l*.5,y+l*.5*a+13)]; dr.polygon(q,fill=(0,0,0,0)); dr.line(q+q[:1],fill=tuple(int(v*.45) for v in b)+(255,),width=4)
        o=np.asarray(im).copy()
    if vet_mau:
        im=Image.fromarray(o,'RGBA'); lay=Image.new('RGBA',im.size,(0,0,0,0)); dr=ImageDraw.Draw(lay)
        for cx,cy in ((70,210),(1960,190),(760,1420),(1290,1380),(480,1300),(300,120)):
            for _ in range(26): x,y=cx+rng.normal(0,38),cy+rng.normal(0,38); r=rng.uniform(4,22); dr.ellipse([x-r,y-r,x+r,y+r*1.25],fill=(88,34,28,165))
        al=np.asarray(im)[...,3].copy(); im=Image.alpha_composite(im,lay.filter(ImageFilter.GaussianBlur(2))); o=np.asarray(im).copy(); o[...,3]=np.minimum(o[...,3],al)
    cut=(yy>hem[None,:])&(yy>430); line=(yy>hem[None,:]-7)&~cut&(yy>430)
    o[line,:3]=(o[line,:3]*.55).astype('uint8'); o[cut,3]=0
    if tay_cat: o[((xx<tay_cat)|(xx>=W-tay_cat))&(yy<424),3]=0
    return Image.fromarray(o,'RGBA')
def dai(mau,kieu='thuong',khoa=None):
    b=np.asarray(Image.open('tex/ao2.png').convert('RGBA')).copy(); A=b[...,3]; ys,xs=np.where(A>128); y0,y1=ys.min(),ys.max(); t=np.clip((yy-y0)/(y1-y0),0,1); k=np.ones((H,W))
    for c in ((.3,.55,.78) if kieu!='da' else (.12,.88)): k-=.24*np.exp(-((t-c-(.03*np.sin(xx/130) if kieu!='da' else 0))/.02)**2)
    b[...,:3]=(rgb(mau)[None,None]*k[...,None]).clip(0,255).astype('uint8'); im=Image.fromarray(b); d=ImageDraw.Draw(im); cy=(y0+y1)//2; kc=rgb(khoa) if khoa else rgb(mau)*1.12
    T=lambda v,s=1:tuple(int(min(255,x*s)) for x in v)+(255,)
    if kieu=='da': d.rounded_rectangle([965,cy-46,1055,cy+46],8,outline=T(kc),width=12); d.line([(1010,cy),(1060,cy)],fill=T(kc),width=9); [d.ellipse([x-5,cy-5,x+5,cy+5],fill=T(rgb(mau),.45)) for x in range(1090,1230,34)]
    elif kieu=='ngoc': d.rounded_rectangle([955,cy-44,1070,cy+44],16,fill=T(kc),outline=T(kc,.5),width=6); d.rounded_rectangle([980,cy-24,1045,cy+24],10,outline=T(kc,.7),width=4)
    else: d.rounded_rectangle([955,cy-52,1035,cy+52],22,fill=T(kc),outline=T(rgb(mau),.55),width=5)
    return im
def quan(mau,hem=.725,ung=None,ung_y=.6,xa_cap=None,S=1024):
    y,x=np.mgrid[0:S,0:S]/S; k=np.ones((S,S))+.03*np.sin(x*60+3*np.sin(y*9)); col=np.broadcast_to(rgb(mau),(S,S,3)).copy()
    if not ung: g=np.clip((y-.6)/.11,0,1); k-=.16*g*np.clip(np.sin(x*150+2*np.sin(x*17)),.35,1)*(hem<.9)
    for c in (.40,.47,.55): k-=.12*np.exp(-((y-c-.02*np.sin(x*22+c*30))/.0025)**2)*(np.sin(x*13+c*40)>0)
    if ung: m=y>ung_y; col[m]=rgb(ung); k[m]=1+.04*np.sin(x[m]*40); k[np.abs(y-ung_y)<.004]=.5; k[np.abs(y-ung_y-.03)<.0025]*=.7; hem=1.01
    if xa_cap: m=y>.56; col[m]=rgb(xa_cap); k[m]=1-.22*(np.abs(((y+x*.12)*26)%1-.5)[m]<.06); hem=1.01
    h=hem+.003*np.sin(x*45); k[(y>h-.004)&(y<=h)]=.5; k[np.abs(y-(h-.022))<.0016]*=.6
    return Image.fromarray(np.dstack([np.clip(col*k[...,None],0,255),np.where((y>h)|(y<.30),0,255)]).astype('uint8'),'RGBA')
def giay(mau,de='#1f1c1a',vien_='#26221f'):
    a=np.asarray(Image.open('tex/giay-goc.png').convert('RGBA')).astype(float); L=a[...,:3].mean(-1); y=np.mgrid[0:1024,0:512][0]; up=(y<925)&(L>105)
    t=np.where((y>925)[...,None],rgb(de)*(.8+.5*L[...,None]/255),rgb(vien_)*(.7+L[...,None]/160)); o=np.where(up[...,None],rgb(mau)*(.55+.5*L[...,None]/255),t)
    sole=(y<925)&(y>690)&((np.mgrid[0:1024,0:512][1]<106)|(np.mgrid[0:1024,0:512][1]>406))&(L<60); o[sole]=rgb(de)
    return Image.fromarray(np.dstack([np.clip(o,0,255),a[...,3]]).astype('uint8'),'RGBA')
if __name__=='__main__':
    import time; t=time.time()
    a=ao('#f4f1ea',co='#ecdfb8',co_hv='cuon',hv_mau='#c9a858',gau='#ecdfb8',gau_hv='cuon',lot='#fbf8f0',dai='#d9c48e',dai_tua=False,ngoc='#2f9d6e'); b=ao('#7d5f45',co='#4c3626',tay_cat=420,tay_gap='#cdb999',lai=1620,tap_de='#5b5361',va=[(560,1380,80)]); c=quan('#333333',ung='#4a3020'); e=giay('#2b3350'); print(time.time()-t)
    s=Image.new('RGB',(2000,1000),'#5080a0')
    for i,(q,z) in enumerate(((a,900),(b,900))): q=q.resize((z,z)); s.paste(q,(i*900,0),q)
    e=e.resize((200,400)); s.paste(e,(1800,0),e); c=c.resize((200,200)); s.paste(c,(1800,500),c); s.save('bvai.png')
