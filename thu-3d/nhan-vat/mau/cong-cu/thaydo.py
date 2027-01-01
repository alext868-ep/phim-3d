# thaydo.py <ma>... : bien the lam thang tren VRM goc (khong can VRoid): doi anh vai/quan/giay, nhuom toc, ma hong, bo toc duoi mu, gan do vao dau (mu long, bui toc + hoa giay)
import json,struct,io,sys,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import vai, ds2
T=ds2.TAM; CT={5126:'<f4',5123:'<u2',5125:'<u4'}
PAL=['#7b4f30','#4a3022','#8a6a4c','#1f1d22','#d8484f','#f6e3c8','#e9a13a','#b9987a']  # mau cho do gan them
def png(im): b=io.BytesIO(); im.save(b,'PNG'); return b.getvalue()
class Luoi:
    def __init__(s): s.P=[];s.N=[];s.U=[];s.I=[];s.n=0
    def mat(s,F,nu,nv,mau):  # F(u,v)->diem ; u vong quanh, v doc; phap tuyen tinh tu luoi
        u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv)); p=np.stack(F(u,v),-1); du=np.gradient(p,axis=1); dv=np.gradient(p,axis=0)
        du[:,0]=du[:,-1]=(p[:,1]-p[:,-2]) if np.allclose(p[:,0],p[:,-1],atol=1e-5) else du[:,0]
        n=np.cross(du,dv); L=np.linalg.norm(n,axis=-1,keepdims=True); c=p.reshape(-1,3).mean(0); n=np.where(L>1e-10,n/np.maximum(L,1e-10),(p-c)/np.maximum(np.linalg.norm(p-c,axis=-1,keepdims=True),1e-9))
        i=np.arange(nu*nv).reshape(nv,nu); a,b,c_,d=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); tri=np.concatenate([np.stack([a,b,c_],1),np.stack([a,c_,d],1)])
        if ((p-c).reshape(-1,3)*n.reshape(-1,3)).sum()<0: n=-n
        pp,nn=p.reshape(-1,3),n.reshape(-1,3); g=np.cross(pp[tri[:,1]]-pp[tri[:,0]],pp[tri[:,2]]-pp[tri[:,0]]); 
        if (g*nn[tri[:,0]]).sum()<0: tri=tri[:,::-1]
        s.P.append(pp);s.N.append(nn);s.U.append(np.full((len(pp),2),[(mau+.5)/len(PAL),.5]));s.I.append(tri+s.n);s.n+=len(pp)
    def cau(s,c,r,mau,R=None,nhieu=0,seed=1,nu=20,nv=12):
        q=np.random.default_rng(seed).uniform(0,6.28,6); R=np.eye(3) if R is None else R
        def F(u,v):
            a,b=u*2*np.pi,(v-.5)*np.pi; k=1+nhieu*(np.sin(7*a+q[0]+3*b)*np.cos(6*b+q[1])+.6*np.sin(13*a+q[2])*np.cos(11*b+q[3]))*np.cos(b); d=np.stack([np.cos(b)*np.cos(a)*r[0]*k,np.sin(b)*r[1]*k,np.cos(b)*np.sin(a)*r[2]*k],-1)@R.T+c; return d[...,0],d[...,1],d[...,2]
        s.mat(F,nu,nv,mau)
def mu_long(L,c,hr):  # c = tam so, hr = ban kinh (x,y,z) bao toc
    rx,ry,rz=hr
    def chop(u,v): a=u*2*np.pi; b=(.02+.98*v)*np.pi/2; k=1+.012*np.sin(4*a)*np.sin(2*b); return c[0]+np.cos(b)*np.cos(a)*rx*k,c[1]+.012+np.sin(b)*ry*k,c[2]+np.cos(b)*np.sin(a)*rz*k
    L.mat(chop,40,14,0)
    def vanh(u,v):  # vanh long xu quanh tran, hoi vat cao o truoc
        a=u*2*np.pi; b=v*2*np.pi; r=.019*(1+.16*np.sin(23*a+2*np.sin(5*b))*np.cos(3*b)+.1*np.sin(41*a+b)); h=c[1]+.018+.012*np.sin(a); return c[0]+np.cos(a)*(rx+.004+r*np.cos(b)),h+r*1.35*np.sin(b),c[2]+np.sin(a)*(rz+.004+r*np.cos(b))
    L.mat(vanh,150,16,2)
    for s in(-1,1):  # up tai: lop da ngoai + long trong tho ra mep
        L.cau(np.array([c[0]+s*(rx-.002),c[1]-.045,c[2]-.008]),(.014,.068,.046),2,nhieu=.07,seed=3,nu=40,nv=24); L.cau(np.array([c[0]+s*(rx+.0045),c[1]-.041,c[2]-.008]),(.012,.054,.034),0,nu=24,nv=14)
    L.cau(np.array([c[0],c[1]-.04,c[2]-rz-.002]),(.075,.055,.016),2,nhieu=.05,seed=5,nu=40,nv=20)  # che gay
def ong_tay(L,p0,p1):  # ong tay ao da tu duoi khuyu toi co tay + co tay lot long (p0 khuyu, p1 co tay, truc gan nhu ngang)
    p0,p1=np.array(p0),np.array(p1); d=(p1-p0); D=np.linalg.norm(d); d/=D; e1=np.cross(d,[0,1,0]); e1/=np.linalg.norm(e1); e2=np.cross(d,e1)
    def ong(u,v): a=u*2*np.pi; r=.043+.009*np.sin(np.clip(v*4,0,1)*np.pi/2)-.006*v+.0015*np.sin(5*a+9*v); q=p0+d*((-.02+v*(D*.95))[...,None])+(np.cos(a)*r)[...,None]*e1+(np.sin(a)*r)[...,None]*e2; return q[...,0],q[...,1],q[...,2]
    L.mat(ong,28,12,0)
    def co(u,v): a=u*2*np.pi; b=v*2*np.pi; r=.013*(1+.16*np.sin(13*a+2*np.sin(5*b))*np.cos(3*b)); R=.044+r*np.cos(b); q=p0+d*((D*.93+1.6*r*np.sin(b))[...,None])+(np.cos(a)*R)[...,None]*e1+(np.sin(a)*R)[...,None]*e2; return q[...,0],q[...,1],q[...,2]
    L.mat(co,80,14,2)
def bui_hoa(L,c,hr):
    d=np.array([.62,.72,-.3]); d/=np.linalg.norm(d); t=c+d*np.array(hr)*1.02
    L.cau(t+d*.012,(.036,.03,.036),3,nhieu=.03,seed=2,nu=36,nv=20); L.cau(t+d*.03,(.02,.016,.02),3,nhieu=.05,seed=4)
    f=c+np.array([.72,.52,.42])*np.array(hr)*1.06; n=np.array([.66,.3,.69]); n/=np.linalg.norm(n); e1=np.cross([0,1,0],n); e1/=np.linalg.norm(e1); e2=np.cross(n,e1)
    for lop,(nc,r,m) in enumerate(((6,.019,4),(5,.012,5))):
        for k in range(nc):
            a=k*6.2832/nc+lop*.5; x=np.cos(a)*e1+np.sin(a)*e2; y=np.cross(n,x); L.cau(f+x*r*.62+n*(.004+lop*.005),(1,1,1),m,R=np.stack([x*r*.72,y*r*.55,n*.0035],1),nu=14,nv=8)
    L.cau(f+n*.012,(.0055,)*3,6,nu=10,nv=8)
XL=dict(mau='#8d9197',lot='#e4e3dd',co='#62666c',gau='#62666c',gau_rong=46,tay_rong=60,dai='#4b4f56')
TIM=dict(mau='#3c2c57',lot='#ece6f2',co='#241838',co_hv='ret',hv_mau='#c9a24e',gau='#241838',gau_hv='ret',gau_rong=110,tay_rong=110,dai_tua=False)
TIM2=dict(mau='#6a4a96',lot='#f3eef8',co='#40296a',co_hv='ret',hv_mau='#b9a3dc',gau='#40296a',gau_rong=60,tay_rong=76,dai_tua=True,dai='#40296a')
DO=dict(mau='#b3322c',lot='#f6f1ea',co='#f0e9e0',gau='#f0e9e0',gau_rong=44,tay_rong=66,dai='#6e1b1b',dai_tua=True)
DS={
 'tu-su-muoi':dict(ten='Tu su muoi (tam)',goc='thieu-nu-linh-can',ao=DO,dai=('#6e1b1b',),quan=dict(mau='#efe6de',hem=1.),giay='#4a1a1a',toc2='#e58aa0',hong=.3),
 'chu-su-ty':dict(ten='Chu su ty (tam)',goc='nu-de-tu',ao=dict(DO,mau='#bb3a33'),dai=('#6e1b1b','ngoc','#eef4f0'),quan=dict(mau='#f3ece4',hem=1.),giay='#4a1a1a',toc2='#f2f5f2',hong=.2),
 'mat-ngua':dict(ten='Su huynh mat ngua (tam)',goc='hoang-thu-lang',ao=dict(DO,mau='#a82e29'),dai=('#6e1b1b',),quan=dict(mau='#3a2422',hem=1.),giay='#2a1414',toc2='#b3322c'),
 'ton-dai-tru':dict(ten='Ton Dai Tru (tam)',goc='tam-to',ao=dict(mau='#232327',lot='#e6e2d6',co='#4d6140',co_hv='cuon',hv_mau='#87a06c',gau='#4d6140',gau_hv='cuon',gau_rong=90,tay_rong=90,dai_tua=False,tui='#6b6f58'),dai=('#4d6140','ngoc','#87b08a'),quan=dict(mau='#1c1c1f',hem=1.),giay='#151517',toc2='#4fa37c'),
 'bach-y-de-tu':dict(ten='Bach y de tu (tam)',goc='thanh-nien-kiem-linh-cac',ao=dict(mau='#f4f5f6',lot='#ffffff',co='#4f86bf',gau='#4f86bf',gau_rong=50,tay_rong=70,dai_tua=True,dai='#4f86bf'),dai=('#4f86bf',),quan=dict(mau='#eef0f3',ung='#2d3a50',ung_y=.62),giay='#2d3a50',toc2='#4f86bf'),
 'hua-moc':dict(ten='Hua Moc',goc='truong-su-huynh',ao=dict(TIM2,gau_rong=60,tay_rong=90,dai='#b9a3dc'),dai=('#40296a','ngoc','#d9cdf0'),quan=dict(mau='#4b3a66',ung='#211933',ung_y=.62),giay='#211933'),
 'trieu-long':dict(ten='Trieu Long',goc='tam-thuc',ao=dict(mau='#26262b',lot='#8d8a84',co='#3a3a41',gau='#3a3a41',gau_rong=46,tay_rong=60,dai='#141417',dai_tua=False),dai=('#141417','da','#7d8088'),quan=dict(mau='#1e1e22',hem=1.),giay='#121214',toc2='#34343b',khan=1,sam=.74),
 'tu-y-hnp':dict(ten='Tu y Hang Nhac',goc='mau-nu-trung-nien',ao=dict(mau='#4a2b6e',lot='#f1eaf6',co='#2b1644',co_hv='cuon',hv_mau='#d2a84c',gau='#2b1644',gau_hv='cuon',gau_rong=80,tay_rong=80,dai='#d2a84c'),dai=('#2b1644','ngoc','#d2a84c'),quan=dict(mau='#2c1a44',hem=1.),giay='#1d1230',toc2='#8a55c9'),
 'vuong-hao-20t':dict(ten='Vuong Hao 20 tuoi',goc='vuong-hao',ao=dict(mau='#7a5a40',lot='#cfc0a2',co='#54402e',tay_cat=330,tay_gap='#634832',lai=1480,dai='#463223',tap_de='#a8977a',va=[(520,1300,70),(1250,1250,60)]),dai=('#463223',),quan=dict(mau='#4a3a2e',hem=.9),giay='#2f2620',quang=1),
 'chuong-mon':dict(ten='Chuong mon Hoang Long',goc='tam-su-huynh',ao=dict(mau='#33629c',lot='#f5f7f9',co='#dfe7ee',co_hv='may',hv_mau='#7f9fc4',gau='#dfe7ee',gau_rong=46,tay_rong=72,dai_tua=False),dai=('#dbe5ec','ngoc','#8fd0b4'),quan=dict(mau='#e3e8ee',hem=1.),giay='#223049'),
 'trung-nien-huyen-dao':dict(ten='Trung nien Huyen Dao',goc='dan-lang-1',ao=dict(mau='#74777b',lot='#d8d7d2',co='#55585c',gau='#55585c',gau_rong=40,tay_rong=60,dai='#47494d'),dai=('#47494d',),quan=dict(mau='#4b4d51',hem=1.),giay='#2c2d30',toc2='#4b4d51'),
 'au-duong':dict(ten='Au Duong lao gia',goc='cam-bao-lao',ao=dict(TIM,nen_hv='ret',nen_mau='#8a6c3c',ngoc='#d9b65a'),dai=('#241838','ngoc','#d9b65a'),quan=dict(mau='#2b2040',hem=1.),giay='#1b1526'),
 'tan-co-loi':dict(ten='Tan Co Loi',goc='ma-truong-lao',ao=dict(TIM,mau='#33294a',hv_mau='#a9adb9'),dai=('#1c142c','ngoc','#a9adb9'),quan=dict(mau='#241c36',hem=1.),giay='#17121f'),
 'ton-hao':dict(ten='Ton Hao',goc='hoang-y-de-tu',ao=dict(mau='#f4f5f6',lot='#ffffff',co='#4f86bf',gau='#4f86bf',gau_rong=50,tay_rong=70,dai_tua=True,dai='#4f86bf'),dai=('#4f86bf',),quan=dict(mau='#eef0f3',ung='#2d3a50',ung_y=.62),giay='#2d3a50',toc2='#f0f0ee'),
 'de-tu-huyen-dao-nam':dict(ten='De tu Huyen Dao nam',goc='de-tu-hnp',ao=TIM2,dai=('#40296a',),quan=dict(mau='#4b3a66',ung='#211933',ung_y=.62),giay='#211933',toc2='#8a68c0'),
 'de-tu-huyen-dao-nu':dict(ten='De tu Huyen Dao nu',goc='nu-de-tu',ao=dict(TIM2,tay_gap='#40296a',lai=1640,gau_rong=50),dai=('#40296a',),quan=dict(mau='#e9e2f2',xa_cap='#40296a'),giay='#2b1f42',toc2='#8a68c0'),
 'truong-su-huynh-ao-den':dict(ten='Truong su huynh ao den',goc='truong-su-huynh',ao=dict(mau='#23252c',lot='#e9ebef',co='#bfc4cc',co_hv='cuon',hv_mau='#7d848f',gau='#bfc4cc',gau_hv='cuon',gau_rong=72,tay_rong=90,dai_tua=True,dai='#c3c8d0'),dai=('#c3c8d0','ngoc','#eef4f2'),quan=dict(mau='#2a2c33',ung='#15161b',ung_y=.62),giay='#15161b'),
 'nu-ky-danh':dict(ten='Nu ky danh',goc='thieu-nu-linh-can',ao=XL,dai=('#4b4f56',),quan=dict(mau='#c9c8c2',hem=1.),giay='#4a4c52',toc2='#62666c',hong=.35,gan=bui_hoa),
 'vuong-hao-ao-da':dict(ten='Vuong Hao ao da',goc='vuong-hao',ao=dict(mau='#7b4f30',lot='#d9c3a0',co='#a98560',co_hv='cuon',hv_mau='#8d6a49',gau='#a98560',gau_hv='cuon',gau_rong=90,tay_rong=100,lai=1560,dai='#3c271b',va=[(520,1300,70)]),dai=('#3c271b','da','#c9a24e'),quan=dict(mau='#54392a',hem=1.),giay='#33241b',hong=.92,gan=mu_long,cat=True,tay=True),
}
def lam(ma):
    k=DS[ma]; d=open(T+k['goc']+'.vrm','rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]; V=J['bufferViews']; A=J['accessors']; N=J['nodes']
    K=[bytes(B[v.get('byteOffset',0):][:v['byteLength']]) for v in V]; iv=lambda i:J['images'][i]['bufferView']
    lay=lambda i:np.frombuffer(K[A[i]['bufferView']],CT[A[i]['componentType']],A[i]['count']*(3 if A[i]['type']=='VEC3' else 1),A[i].get('byteOffset',0))
    dai=vai.dai(*k['dai']); ao=vai.ao(**k['ao']); ao.alpha_composite(dai)
    for m in J['materials']:
        i=J['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']; q=m['name']; anh=lambda:Image.open(io.BytesIO(K[iv(i)])).convert('RGBA')
        if 'Tops_01_CLOTH_01' in q: K[iv(i)]=png(dai)
        if 'Tops_01_CLOTH_02' in q: K[iv(i)]=png(ao)
        if 'Bottoms_01' in q: K[iv(i)]=png(vai.quan(**k['quan']))
        if 'Shoes_01' in q: K[iv(i)]=png(vai.giay(k['giay']))
        if ('HAIR_02' in q or (k.get('khan') and 'HAIR_03' in q)) and k.get('toc2'):
            f=anh(); a=np.asarray(f).astype(float); l=a[...,:3].mean(-1,keepdims=True)/255; a[...,:3]=np.clip(np.array(vai.rgb(k['toc2']))*(.6+.6*l),0,255); K[iv(i)]=png(Image.fromarray(a.astype('uint8')))
        if k.get('sam') and ('Face_00_SKIN' in q or 'Body_00_SKIN' in q):  # da sam
            f=anh(); a=np.asarray(f).astype(float); a[...,:3]*=np.array([.97,.93,.9])*k['sam']**.5*1.02; K[iv(i)]=png(Image.fromarray(np.clip(a,0,255).astype('uint8')))
        if k.get('quang') and ('Face_00_SKIN' in q or 'Body_00_SKIN' in q):  # da tai xanh, mat tham quang
            f=anh(); a=np.asarray(f).astype(float); g=a[...,:3].mean(-1,keepdims=True); a[...,:3]=(a[...,:3]*.62+g*.38)*[.97,1.,1.01]; f=Image.fromarray(np.clip(a,0,255).astype('uint8'))
            if 'Face' in q:
                al=f.split()[3]; z=f.width/1024; lp=Image.new('RGBA',f.size,(92,66,92,0)); dr=ImageDraw.Draw(lp); [dr.ellipse([(cx-70)*z,(598-20)*z,(cx+70)*z,(598+20)*z],fill=(84,56,88,190)) for cx in(330,694)]; f.alpha_composite(lp.filter(ImageFilter.GaussianBlur(11*z))); f.putalpha(al)
            K[iv(i)]=png(f)
        if 'Face_00_SKIN' in q and k.get('hong'):
            f=anh(); al=f.split()[3]; z=f.width/1024; lp=Image.new('RGBA',f.size,(226,78,66,0)); dr=ImageDraw.Draw(lp)
            for cx in(318,706): dr.ellipse([(cx-66)*z,(650-36)*z,(cx+66)*z,(650+36)*z],fill=(226,78,66,int(120*k['hong'])))
            if k['hong']>.9: dr.ellipse([(510-26)*z,(628-16)*z,(510+26)*z,(628+16)*z],fill=(226,78,66,70))
            f.alpha_composite(lp.filter(ImageFilter.GaussianBlur(20*z))); f.putalpha(al); K[iv(i)]=png(f)
    if k.get('gan'):
        cha={c:i for i,x in enumerate(N) for c in x.get('children',[])}; hd=J['extensions']['VRMC_vrm']['humanoid']['humanBones']['head']['node']
        def mt(i):
            x=N[i]; a,b,c,w=x.get('rotation',[0,0,0,1]); R=np.array([[1-2*(b*b+c*c),2*(a*b-c*w),2*(a*c+b*w)],[2*(a*b+c*w),1-2*(a*a+c*c),2*(b*c-a*w)],[2*(a*c-b*w),2*(b*c+a*w),1-2*(a*a+b*b)]])*np.array(x.get('scale',[1,1,1])); M=np.eye(4); M[:3,:3]=R; M[:3,3]=x.get('translation',[0,0,0]); return mt(cha[i])@M if i in cha else M
        M=np.linalg.inv(mt(hd)); hair=next(m for m in J['meshes'] if 'Hair' in m['name']); pr=hair['primitives']; P=lay(pr[0]['attributes']['POSITION']).reshape(-1,3); mat_=next(m for m in J['meshes'] if 'Face' in m['name'])['primitives']; fy=max(A[p['attributes']['POSITION']]['max'][1] for p in mat_); cam=min(A[p['attributes']['POSITION']]['min'][1] for p in mat_)
        y0=cam+(fy-cam)*.62; c=np.array([0,y0,-.022]); tr=P[(P[:,1]>y0)&(P[:,1]<fy+.012)]; hr=(np.abs(tr[:,0]).max()+.004,fy-y0+.022,np.abs(tr[:,2]-c[2]).max()+.004); print(ma,'tam',c.round(3),'bk',np.round(hr,3))
        if k.get('cat'):  # bo bui toc / toc nam tren vanh mu
            for p in pr+[q for m in J['meshes'] if 'Body' in m['name'] for q in m['primitives'] if 'HairBack' in J['materials'][q['material']]['name']]:
                PP=lay(p['attributes']['POSITION']).reshape(-1,3); I=lay(p['indices']).reshape(-1,3); giu=PP[I][:,:,1].max(1)<y0+.05; I=I[giu] if giu.any() else I[:1]; a=A[p['indices']]; V.append(dict(buffer=0,byteLength=0)); K.append(I.astype(CT[a['componentType']]).tobytes()); A.append(dict(bufferView=len(V)-1,componentType=a['componentType'],count=int(I.size),type='SCALAR')); p['indices']=len(A)-1
        def them(x,typ,ct,**kw): V.append(dict(buffer=0,byteLength=0)); K.append(x.tobytes()); A.append(dict(bufferView=len(V)-1,componentType=ct,count=len(x),type=typ,**kw)); return len(A)-1
        im=Image.new('RGB',(64*len(PAL),64)); [im.paste(x,(64*i,0,64*i+64,64)) for i,x in enumerate(PAL)]; V.append(dict(buffer=0,byteLength=0)); K.append(png(im)); J['images'].append(dict(name='Do gan them',mimeType='image/png',bufferView=len(V)-1)); J['textures'].append(dict(sampler=0,source=len(J['images'])-1)); tx=len(J['textures'])-1
        m=json.loads(json.dumps(next(m for m in J['materials'] if 'Bottoms_01' in m['name']))); m['name']='Do_gan_them_CLOTH'; m.pop('normalTexture',None); m.pop('emissiveTexture',None); m['emissiveFactor']=[0,0,0]; m['alphaMode']='OPAQUE'; m.pop('alphaCutoff',None); m['doubleSided']=True; m['pbrMetallicRoughness']['baseColorTexture']=dict(index=tx)
        e=m['extensions']['VRMC_materials_mtoon']; [e.pop(q,None) for q in list(e) if 'Texture' in q]; e['shadeMultiplyTexture']=dict(index=tx); J['materials'].append(m)
        hb=J['extensions']['VRMC_vrm']['humanoid']['humanBones']; viec=[(hd,lambda L:k['gan'](L,c,hr))]
        if k.get('tay'): viec+=[(hb[b+'LowerArm']['node'],lambda L,b=b:ong_tay(L,mt(hb[b+'LowerArm']['node'])[:3,3],mt(hb[b+'Hand']['node'])[:3,3])) for b in('left','right')]
        for nut,ve in viec:
            L=Luoi(); ve(L); M=np.linalg.inv(mt(nut)); PP=np.einsum('ij,kj->ki',M[:3,:3],np.concatenate(L.P))+M[:3,3]; NN=np.einsum('ij,kj->ki',M[:3,:3],np.concatenate(L.N)); NN/=np.linalg.norm(NN,axis=1,keepdims=True); PP=PP.astype('<f4')
            J['meshes'].append(dict(name='Do gan them',primitives=[dict(attributes=dict(POSITION=them(PP,'VEC3',5126,min=PP.min(0).tolist(),max=PP.max(0).tolist()),NORMAL=them(NN.astype('<f4'),'VEC3',5126),TEXCOORD_0=them(np.concatenate(L.U).astype('<f4'),'VEC2',5126)),indices=them(np.concatenate(L.I).astype('<u4').ravel(),'SCALAR',5125),material=len(J['materials'])-1,mode=4)]))
            N.append(dict(name='Do_gan_them',mesh=len(J['meshes'])-1)); N[nut].setdefault('children',[]).append(len(N)-1)
    J['extensions']['VRMC_vrm']['meta']['name']=k['ten']; o=bytearray()
    for v,b in zip(V,K): o+=b'\0'*(-len(o)%4); v['byteOffset']=len(o); v['byteLength']=len(b); o+=b
    o+=b'\0'*(-len(o)%4); J['buffers'][0]['byteLength']=len(o); j=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4)
    open(T+ma+'.vrm','wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(o),len(j),0x4E4F534A)+j+struct.pack('<II',len(o),0x4E4942)+bytes(o)); print(ma,'xong')
if __name__=='__main__':
    for a in sys.argv[1:] or DS: lam(a)
