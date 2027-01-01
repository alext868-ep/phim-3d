# bienthe2.py <thu muc nhan-vat> : 4 bien the chuong 51-70 lam thang tu VRM co san (cha gia, me gia, Tieu Luc, Vuong Hao mat tu vi)
import sys,json,struct,io,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import vai,thaydo,lamdep
from nv import da_mat
N=sys.argv[1]; V0=os.path.join(os.path.dirname(os.path.abspath(__file__)),'vl/')
KHUNG=dict(
 **{'cha-gia':dict(ten='Cha Vuong Lam (5 nam sau)',goc='cha',ao=dict(mau='#6b4a32',lot='#e8dec8',co='#4a3222',gau='#4a3222',gau_rong=56,tay_cat=330,tay_gap='#d9c8a6',lai=1560,dai='#3b2a1e'),dai=('#3b2a1e',),quan=dict(mau='#3f342c',hem=.9),giay='#3a2c22',bac=.62,nhan=2.6),
 'me-gia':dict(ten='Me Vuong Lam (5 nam sau)',goc='me',ao=dict(mau='#8fb4c9',lot='#fbf7ee',co='#4f7f9c',gau='#4f7f9c',gau_rong=60,tay_cat=330,tay_gap='#f0e8d8',dai='#3f6a86'),dai=('#3f6a86',),quan=dict(mau='#e3dccf',hem=1.),giay='#2c2724',bac=.42,nhan=1.9),
 'tieu-luc':dict(ten='Tieu Luc',goc='de-tu-hnp',ao=dict(mau='#8a6442',lot='#e0cfac',co='#5a3f2a',gau='#5a3f2a',gau_rong=40,tay_rong=56,lai=1640,dai='#4a3424',tap_de='#c2ab84',va=[(1250,1250,60)]),dai=('#4a3424',),quan=dict(mau='#4f4133',hem=1.),giay='#3a2c20',toc2='#8a6442',sam=.84),
 'vuong-hao-mat-tu-vi':dict(ten='Vuong Hao (mat tu vi)',goc='vuong-hao-20t',ao=dict(mau='#6f5743',lot='#bfb096',co='#4c3b2d',tay_cat=330,tay_gap='#5c4634',lai=1480,dai='#403025',va=[(520,1300,70),(1250,1250,60)]),dai=('#403025',),quan=dict(mau='#433830',hem=.9),giay='#2b241f',nhot=1)})
def nho(b):
    im=Image.open(io.BytesIO(b)); 
    if max(im.size)<=1024: return b
    k=1024/max(im.size); return thaydo.png(im.convert('RGBA').resize((round(im.width*k),round(im.height*k)),Image.LANCZOS))
def nep(f,nhan,mau=(96,58,44)):
    al=f.split()[3]; z=f.width/1024; L=Image.new('RGBA',f.size,mau+(0,)); d=ImageDraw.Draw(L)
    bz=lambda p0,p1,p2:[(((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0]),((1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1])) for t in np.linspace(0,1,24)]
    ds=[((462,690),(425,715),(408,768),1),((305,606),(345,628),(398,608),.8),((262,560),(245,566),(228,578),.8),((262,548),(244,546),(226,548),.6),((420,345),(470,335),(512,338),.7),((395,385),(460,374),(512,378),.7)]
    if nhan>2.3: ds+=[((400,300),(460,290),(512,293),.6),((312,620),(350,647),(400,624),.7),((430,800),(415,815),(410,845),.7),((330,690),(318,730),(330,775),.5)]
    for a,b,c,m in ds:
        for s in(0,1):
            q=[((1024-x if s else x)*z,y*z) for x,y in bz(a,b,c)]
            for i in range(len(q)-1): d.line([q[i],q[i+1]],fill=mau+(int(min(230,70+55*nhan)*m),),width=max(1,round(3.2*z*(1-.7*abs(i/23*2-1)))))
    f.alpha_composite(L.filter(ImageFilter.GaussianBlur(.9*z))); f.putalpha(al); return f
def lam(ma):
    k=KHUNG[ma]; g=V0+k['goc']+'.vrm'; g=g if os.path.exists(g) else f"{N}/{k['goc']}.vrm"; d=open(g,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]; V=J['bufferViews']; J.get('extras',{}).pop('lamdep',None)
    K=[bytes(B[v.get('byteOffset',0):][:v['byteLength']]) for v in V]; dai=vai.dai(*k['dai']); ao=vai.ao(**k['ao']); ao.alpha_composite(dai); xong=set()
    for m in J['materials']:
        t=m['pbrMetallicRoughness'].get('baseColorTexture')
        if not t: continue
        i=J['images'][J['textures'][t['index']]['source']]['bufferView']; q=m['name']
        if 'HAIR' in q and k.get('bac'): # mau nhan vao toc bac sang len
            e=m['extensions']['VRMC_materials_mtoon']; c=m['pbrMetallicRoughness'].get('baseColorFactor',[1,1,1,1]); print('  toc',q[:34],np.round(c,2))
        if i in xong: continue
        xong.add(i); im=lambda:Image.open(io.BytesIO(K[i])).convert('RGBA')
        if 'Tops_01_CLOTH_01' in q: K[i]=nho(thaydo.png(dai))
        elif 'Tops_01_CLOTH_02' in q: K[i]=nho(thaydo.png(ao))
        elif 'Bottoms_01' in q: K[i]=nho(thaydo.png(vai.quan(**k['quan'])))
        elif 'Shoes_01' in q: K[i]=nho(thaydo.png(vai.giay(k['giay'])))
        elif 'HAIR_02' in q and k.get('toc2'):
            f=im(); a=np.asarray(f).astype(float); l=a[...,:3].mean(-1,keepdims=True)/255; a[...,:3]=np.clip(np.array(vai.rgb(k['toc2']))*(.6+.6*l),0,255); K[i]=thaydo.png(Image.fromarray(a.astype('uint8')))
        elif 'HAIR' in q.upper() and k.get('bac'):
            f=im(); a=np.asarray(f).astype(float); h,w=a.shape[:2]; r=np.random.default_rng(8); s=lamdep.nhieu1(w,max(6,w//7),r)*.6+lamdep.nhieu1(w,max(6,w//20),r)*.5; W=np.clip(.5+1.6*(s+k['bac']-.5),0,1)[None,:,None]; l=a[...,:3].mean(-1,keepdims=True); a[...,:3]=a[...,:3]*(1-W)+np.clip(118+l*1.1,0,225)*np.array([.97,.98,1.])*W; K[i]=thaydo.png(Image.fromarray(np.clip(a,0,255).astype('uint8')))
        elif 'Face_00_SKIN' in q or 'Body_00_SKIN' in q:
            f=im(); a=np.asarray(f).astype(float); g_=a[...,:3].mean(-1,keepdims=True)
            if k.get('nhot'): a[...,:3]=(a[...,:3]*.7+g_*.3)*[1.0,1.01,1.03]*1.04
            if k.get('sam'): a[...,:3]*=np.array([.97,.92,.88])*k['sam']**.5*1.02
            f=Image.fromarray(np.clip(a,0,255).astype('uint8'))
            if 'Face' in q and k.get('nhan'): f=nep(f,k['nhan'])
            if 'Face' in q and k.get('nhot'):
                al=f.split()[3]; z=f.width/1024; lp=Image.new('RGBA',f.size,(74,58,84,0)); dr=ImageDraw.Draw(lp); [dr.ellipse([(cx-80)*z,(600-24)*z,(cx+80)*z,(600+24)*z],fill=(96,72,98,135)) for cx in(330,694)]; [dr.ellipse([(cx-44)*z,(745-80)*z,(cx+44)*z,(745+80)*z],fill=(110,84,92,30)) for cx in(290,734)]; f.alpha_composite(lp.filter(ImageFilter.GaussianBlur(17*z))); f.putalpha(al)
            K[i]=thaydo.png(f)
    J['extensions']['VRMC_vrm']['meta']['name']=k['ten']; o=bytearray()
    for v,b in zip(V,K): o+=b'\0'*(-len(o)%4); v['byteOffset']=len(o); v['byteLength']=len(b); o+=b
    o+=b'\0'*(-len(o)%4); J['buffers'][0]['byteLength']=len(o); j=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4); p=f'{N}/{ma}.vrm'
    open(p,'wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(o),len(j),0x4E4F534A)+j+struct.pack('<II',len(o),0x4E4942)+bytes(o)); lamdep.lam(p,ma)
if __name__=='__main__': [lam(a) for a in sys.argv[2:] or KHUNG]
