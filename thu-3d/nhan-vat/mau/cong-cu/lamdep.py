# lamdep.py <ma>... : nang cap ve ngoai thang tren VRM da gon (texture 1024): vai det + nep ao, mat sang, moi/ma/song mui, toc co lon mau, quan (neu dang de chan tran)
# dung: python lamdep.py <thu muc nhan-vat> <ma>...   ; danh dau extras.lamdep de khong lam hai lan
import sys,json,struct,io,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import vai
QUAN={'vuong-lam-15t-ao-do':dict(mau='#ece5da',hem=1.),'vuong-lam-15t-ao-xam':dict(mau='#8b8f94',hem=1.)}
def muot(x): return x*x*(3-2*x)
def nhieu1(n,chu,rng):  # nhieu 1 chieu muot, chu = so nut
    k=rng.uniform(-1,1,chu+3); t=np.linspace(0,chu,n); i=t.astype(int); f=muot(t-i); return k[i]*(1-f)+k[i+1]*f
def ban_do_ao(w,h,seed=7):
    r=np.random.default_rng(seed); y,x=np.mgrid[0:h,0:w]; u=x/w; v=y/h; M=np.ones((h,w))
    vg=lambda n,chu:np.stack([nhieu1(n,chu,r)])[0]
    def tuan(chu):  # nhieu khep vong theo be rong than ao (u .19-.81) de khong lo duong noi sau lung
        k=r.uniform(-1,1,chu); return lambda t:(lambda q:k[np.floor(q).astype(int)%chu]*(1-muot(q%1))+k[(np.floor(q).astype(int)+1)%chu]*muot(q%1))(t*chu)
    M+=.02*np.where((x//2+y//2)%2,1,-1)+.007*vg(h,300)[:,None]+.007*vg(w,300)[None]  # soi vai
    t=(u-.19)/.62; A,B,C=tuan(30),tuan(13),tuan(17); lech=.012*np.sin(v*11+t*6)
    g=np.tanh(4.5*(.6*A(t+lech)+.7*B(t+lech*1.5))); duoi=np.clip((v-.565)/.05,0,1); M+=np.where(v>.565,(np.minimum(g,0)*.24+np.maximum(g,0)*.07)*duoi*(.55+.45*np.clip((v-.57)/.35,0,1)),0)
    than=(v>.2)&(v<.515); q=np.tanh(4*(C(t+.10*np.sign(u-.5)*(v-.35))+.25)); M+=np.where(than,np.minimum(q,0)*.2*np.clip((v-.33)/.15,0,1),0)
    tay=v<.2; d=np.tanh(4*(tuan(38)(u+v*.5)+.3)); M+=np.where(tay,np.minimum(d,0)*.17,0)
    for c,rong,manh in((.505,.03,.16),(.58,.035,.22),(.985,.05,.1),(.215,.03,.08)): M-=manh*np.exp(-((v-c)/rong)**2)  # bong duoi that lung, gau, vai
    return M[...,None]
def nhan(im,M,lanh=.5):  # nhan do sang, cho toi nga lanh - cho sang nga am
    a=np.asarray(im).astype(float); d=M-1; c=a[...,:3]*M; c[...,2]*=1-.35*lanh*d[...,0]; c[...,0]*=1+.18*lanh*d[...,0]; a[...,:3]=np.clip(c,0,255); return Image.fromarray(a.astype('uint8'))
def lop(im,ve,mo):  # ve(draw,z) len lop rieng, lam mo, giu alpha goc
    al=im.split()[3]; z=im.width/1024; L=Image.new('RGBA',im.size,(0,0,0,0)); ve(ImageDraw.Draw(L),z); a=np.asarray(L).astype(float); p=a.copy(); p[...,:3]*=a[...,3:]/255
    q=np.stack([np.asarray(Image.fromarray(np.clip(p[...,k],0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(mo*z))) for k in range(4)],-1).astype(float); A=q[...,3:]/255; o=np.asarray(im).astype(float); o[...,:3]=o[...,:3]*(1-A)+q[...,:3]; o=Image.fromarray(np.clip(o,0,255).astype('uint8')); o.putalpha(al); return o
def mat_(im):  # long den: day trong sang hon, vien ngoai dam, tia
    a=np.asarray(im).astype(float); w,h=im.size; y,x=np.mgrid[0:h,0:w]
    for cx in(.252,.746):
        u=(x/w-cx)/.056; v=(y/h-.508)/.245; r=np.hypot(u,v); t=np.arctan2(v,u); trong=r<1
        day=np.clip(1-np.hypot(u*.9,(v-.62)*1.25),0,1)**1.3; tia=.5+.5*np.sin(t*26+2*np.sin(t*5)); vong=np.exp(-((r-.66)/.2)**2)*np.clip(v+.35,0,1)
        for k,mau in enumerate((96,128,176)): a[...,k]=np.where(trong,a[...,k]*(1.05)+day*mau*(.5+.28*tia)+vong*tia*mau*.22,a[...,k])
        a[...,:3]*=np.where(trong&(r>.88),.72,1)[...,None]
    return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def sang_mat(im):
    im=im.copy(); d=ImageDraw.Draw(im); w,h=im.size
    for cx in(.195,.69): d.ellipse([(cx-.0135)*w,.375*h,(cx+.0135)*w,.45*h],fill=(255,255,255,245))
    return im
def toc(im,seed=3):
    a=np.asarray(im).astype(float); h,w=a.shape[:2]; r=np.random.default_rng(seed); v=np.linspace(0,1,h)[:,None]
    s=.5*nhieu1(w,w//5,r)+.5*nhieu1(w,w//16,r); L=a[...,:3].mean(-1)
    k=1+.34*np.tanh(2*s)[None]*(.6+.4*v); a[...,:3]*=k[...,None]; a[...,0]+=3*v; a[...,1]+=5*v; a[...,2]+=13*v; return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def mat_da(im):
    def ve(d,z):
        E=lambda x,y,a,b,c: d.ellipse([(x-a)*z,(y-b)*z,(x+a)*z,(y+b)*z],fill=c)
        for c in(318,706): E(c,664,58,22,(238,128,108,30))
        E(512,652,13,8,(226,120,100,55)); E(512,792,40,6,(206,112,98,70))
    return lop(im,ve,12)
def ong_quan(im,P,U,I,mau):  # to ong quan len da ong chan (luoi quan goc bi cat ngan): tam giac co y .07-.75, gan truc giua
    w,h=im.size; T=P[I].mean(1); ch=I[(T[:,1]>.07)&(T[:,1]<.75)&(abs(T[:,0])<.3)]; L=Image.new('L',im.size,0); D=ImageDraw.Draw(L); Y=np.full((h,w),.4)
    for t in ch:
        q=[(U[k,0]*w,U[k,1]*h) for k in t]; D.polygon(q,fill=255,outline=255)
    L=np.asarray(L.filter(ImageFilter.MaxFilter(5)))>0; y,x=np.mgrid[0:h,0:w]; r=np.random.default_rng(5); n=np.tanh(4*nhieu1(w,90,r)[np.clip(x+(9*np.sin(y*.05)).astype(int),0,w-1)]); k=1+np.minimum(n,0)*.16+.02*np.where((x//2+y//2)%2,1,-1)
    a=np.asarray(im).astype(float); a[L,:3]=np.clip(np.array(vai.rgb(mau))*k[L][:,None],0,255); print('  ong quan',len(ch),'tam giac',int(L.sum()),'px'); return Image.fromarray(a.astype('uint8'))
def lam(p,ma):
    d=open(p,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]; V=J['bufferViews']
    if J.get('extras',{}).get('lamdep'): print(ma,'da lam roi'); return
    K=[bytes(B[v.get('byteOffset',0):][:v['byteLength']]) for v in V]; xong=set()
    for m in J['materials']:
        t=m['pbrMetallicRoughness'].get('baseColorTexture')
        if not t: continue
        i=J['images'][J['textures'][t['index']]['source']]['bufferView']; q=m['name']; e=m['extensions']['VRMC_materials_mtoon']
        if 'CLOTH' in q: e['shadingToonyFactor']=.88; e['parametricRimColorFactor']=[.09,.09,.1]; e['parametricRimFresnelPowerFactor']=4
        if 'HAIR' in q: e['parametricRimColorFactor']=[.1,.12,.17]; e['parametricRimFresnelPowerFactor']=3.5
        if i in xong: continue
        xong.add(i); im=Image.open(io.BytesIO(K[i])).convert('RGBA'); o=None
        if 'Tops_01_CLOTH_02' in q: o=nhan(im,ban_do_ao(*im.size))
        elif 'EyeIris' in q: o=mat_(im)
        elif 'EyeHighlight' in q: o=sang_mat(im)
        elif 'Face_00_SKIN' in q: o=mat_da(im)
        elif 'HAIR' in q: o=toc(im)
        elif 'Body_00_SKIN' in q and ma in QUAN:
            pr=next(x for g in J['meshes'] for x in g['primitives'] if J['materials'][x['material']]['name']==q); A=J['accessors']
            def doc(k,t,c):
                z=A[k]; vv=V[z['bufferView']]; N=np.dtype(t).itemsize; st=vv.get('byteStride') or N*c; raw=np.frombuffer(K[z['bufferView']],'u1')[z.get('byteOffset',0):]; n=z['count']//(c if z['type']=='SCALAR' else 1)
                return np.stack([np.frombuffer(raw[np.add.outer(np.arange(n)*st+N*j,np.arange(N))].tobytes(),t) for j in range(c)],1)
            o=ong_quan(im,doc(pr['attributes']['POSITION'],'<f4',3),doc(pr['attributes']['TEXCOORD_0'],'<f4',2),doc(pr['indices'],{5123:'<u2',5125:'<u4'}[A[pr['indices']]['componentType']],3),QUAN[ma]['mau'])
        if o: b=io.BytesIO(); o.save(b,'PNG'); K[i]=b.getvalue()
    J.setdefault('extras',{})['lamdep']=1; o=bytearray()
    for v,b in zip(V,K): o+=b'\0'*(-len(o)%4); v['byteOffset']=len(o); v['byteLength']=len(b); o+=b
    o+=b'\0'*(-len(o)%4); J['buffers'][0]['byteLength']=len(o); j=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4)
    open(p,'wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(o),len(j),0x4E4F534A)+j+struct.pack('<II',len(o),0x4E4942)+bytes(o)); print(ma,'xong',round(len(o)/1e6,1),'MB')
if __name__=='__main__':
    for a in sys.argv[2:]: lam(f'{sys.argv[1]}/{a}.vrm',a)
