# dung nhan vat = mau + vai diem sua
from toc import *; import vai, sys
from PIL import Image, ImageDraw, ImageFilter
TAM='/Users/tsun/Documents/phim-claude/vroid-tam/'; HM='a1979d8b222ec9389781d225b3fac866f475726a'
hx=lambda h:[int(h.lstrip('#')[i:i+2],16)/255 for i in (0,2,4)]
def setc(V,i,idb,c):
    n=[0]
    def fn(p):
        if p[0][:2]==[1,2] and p[0][2]==idb and len(p)<=3 and p[-1][0]==3 and p[-1][1]==2:
            p[-1][2]=ser([fl(k+1,x) for k,x in enumerate(list(c)+[1.]) if x]); n[0]+=1; return True
    V.edit(i,fn); return n[0]
def cols(V,i):
    r=[]
    def cb(p):
        if p[0][:2]==[1,2] and len(p[0][2])==40 and len(p)==2 and p[1][0]==3 and p[1][1]==2:
            q=P(p[1][2])
            if q and all(e[1]==5 and e[0]<=4 for e in q): r.append(p[0][2])
    V.scan(i,cb); return r
def img(V,i,k=0): return Image.open(io.BytesIO(V.pngs(i)[k])).convert('RGBA')
HUL=np.load('hull.npz')
def bk(y,a,mau='kho2'):   # ban kinh toc tai do cao y, goc a (do)
    R=HUL[mau]; i=min(max((y+.05)/.01,0),len(R)-1.001); j=(a%360)/5; i0,j0=int(i),int(j)%72; f,g=i-i0,j-int(j)
    r=lambda u:(1-g)*R[u,j0]+g*R[u,(j0+1)%72]; return (1-f)*r(i0)+f*r(i0+1)
def vongdau(y,tilt=0,ho=.004,n=48,mau='kho2',a0=0,a1=360,mem=3):
    A_=np.linspace(a0,a1,n); rr=np.array([bk(y+tilt*math.cos(math.radians(a)),a,mau) for a in A_])
    if mem:
        ext=np.concatenate([rr[-9:-1],rr,rr[1:9]]); k=np.ones(2*mem+1)/(2*mem+1); mx=np.array([ext[max(0,i-2):i+3].max() for i in range(len(ext))]); rr=np.convolve(mx,k,'same')[8:-8]
    P_=[];N_=[]
    for a,r in zip(A_,rr):
        t=math.radians(a); m=np.array([math.sin(t),0,math.cos(t)]); P_.append(np.array([0,y+tilt*math.cos(t),-.03])+m*(r+ho)); N_.append(m)
    return P_,N_
# ---------- phu kien dau (toa do theo xuong dau, met)
LUNG=np.array([0,1,-.42]); LUNG/=np.linalg.norm(LUNG)
def bui_cao(T,t6,mat,c=(0,.2,-.055),r=.031,h=.062,d=LUNG):
    c=np.array(c,float); p,n=ong(c-d*.006,c+d*h,10); n2=[np.cross(d,k)/np.linalg.norm(np.cross(d,k)) for k in n]; T.group('Bui',mat,[(p,n,2*r,2*r,'bau',24),(p,n2,2*r,2*r,'bau',24)],t6)
    S_=[]   # vai lon quan
    for k in range(3):
        t=np.linspace(0,1,14); a=t*4.6+k*2.1; y=.008+h*(.15+.2*k)+t*.012; P_=[];N_=[]
        for aa,yy in zip(a,y):
            x_=np.array([1.,0,0]); f_=np.cross(x_,d); m=math.sin(aa)*x_+math.cos(aa)*f_; rr=r*.93*math.sin(math.pi*min(.93,max(.07,(yy+.006)/(h+.012))))**.5; q=m*rr+d*yy; P_.append(c+q); N_.append(m)
        S_.append((P_,N_,.017,.008,'nhon',None))
    T.group('Lon bui',mat,S_,t6)
def quan_mu(T,t6,mat,mat2=None,c=(0,.2,-.055),r=.031,d=LUNG,cao=.034,tram=.075):
    c=np.array(c,float); q=c+d*.012; x=np.array([1.,0,0]); f=np.cross(x,d)
    def vg(R,y): 
        a=np.linspace(0,2*np.pi,26); m=[math.sin(t)*x+math.cos(t)*f for t in a]; return [q+k*R+d*y for k in m],m
    p,n=vg(r+.003,0); p2,n2=vg(r+.005,-.008); S_=[(p,n,.016,.004,'deu',50),(p2,n2,.004,.006,'deu',50)]
    b=q+f*(r+.006); pp,nn=ong(b-d*.008,b+d*cao,8,f); S_.append((pp,nn,.03,.006,'la',None))
    for s in(-1,1):
        b2=q+f*(r*.72)+x*s*.022; pp,nn=ong(b2-d*.006,b2+d*cao*.72,7,f+x*s*.7); S_.append((pp,nn,.018,.005,'la',None))
    T.group('Quan',mat,S_,t6)
    if mat2: pp,nn=ong(b+f*.003-d*.003,b+f*.003+d*.012,7,f); T.group('Ngoc quan',mat2,[(pp,nn,.011,.006,'bau',None)],t6)
    if tram: pp,nn=ong(q+d*.006-x*tram,q+d*.006+x*tram,7,f); T.group('Tram',mat,[(pp,nn,.005,.005,'deu',None),(*ong(q+d*.006+x*tram*.9,q+d*.006+x*(tram+.02),7,f),.014,.008,'bau',None)],t6)
def day_buoc(T,t6,mat,c=(0,.2,-.055),r=.031,d=LUNG,duoi=True):
    c=np.array(c,float); q=c+d*.008; x=np.array([1.,0,0]); f=np.cross(x,d); a=np.linspace(0,2*np.pi,22); m=[math.sin(t)*x+math.cos(t)*f for t in a]
    S_=[([q+k*(r*.9) for k in m],m,.013,.007,'deu',40)]
    if duoi:
        for s in(-1,1):
            b=q-f*r*.9+x*s*.006; pts=[b,b-f*.014+x*s*.01-d*.006,b-f*.02+x*s*.018-np.array([0,.03,0]),b-f*.022+x*s*.022-np.array([0,.06,0])]; S_.append((pts,[-f]*4,.012,.002,'deu',None))
    T.group('Day buoc',mat,S_,t6)
def tram_ngang(T,t6,mat,c,d=(1,.12,0),L=.075,day=.0055,dau=True):
    c=np.array(c,float); d=np.array(d,float); d/=np.linalg.norm(d); S_=[(*ong(c-d*L,c+d*L,7,(0,0,1)),day,day,'deu',None)]
    if dau: S_.append((*ong(c+d*(L-.004),c+d*(L+.016),7,(0,0,1)),.013,.01,'bau',None))
    T.group('Tram',mat,S_,t6)
def khan_dau(T,t6,mat,y=.122,w=.028,duoi=True,nghieng=.012,mau='kho2'):
    p,n=vongdau(y,nghieng,.005,mau=mau,a0=180,a1=540); S_=[(p,n,w,.004,'deu',90)]
    if duoi:
        b=np.array([0,y-nghieng,-.03-bk(y-nghieng,180,mau)-.012]); S_.append((*ong(b+[-.012,.004,0],b+[.012,.004,0],6,(0,0,-1)),.022,.014,'bau',None))
        for s in(-1,1): S_.append(([b,b+[s*.012,-.03,-.006],b+[s*.022,-.075,-.004],b+[s*.026,-.115,.004]],[np.array([s*.2,0,-1.])]*4,.02,.002,'deu',None))
    T.group('Khan dau',mat,S_,t6)
def mu_vai(T,t6,mat,mat2=None,y=.125,cao=.1,mau='kho2'):
    S_=[]; p0,n0=vongdau(y,.01,.006,mau=mau,mem=5,a0=180,a1=540); c=np.array([0,0,-.03])
    for t in np.linspace(0,1,20):
        k=math.sqrt(max(0,1-(t*.97)**2.3)); p=[c+(q-c)*[k,1,k]+np.array([0,cao*t,0]) for q in p0]; n=[a*(1-t*.8)+np.array([0,t,0]) for a in n0]; S_.append((p,n,.026,.0025,'deu',90))
    T.group('Mu vai',mat,S_,t6); p,n=vongdau(y-.004,.01,.0095,mau=mau,mem=5,a0=180,a1=540); T.group('Vanh mu',mat2 or mat,[(p,n,.024,.006,'deu',90)],t6)
def mai_dai(T,t6,mat,dai=.3,x=.082,z=.045):   # hai lon toc mai dai truoc vai
    S_=[]
    for s in(-1,1):
        for k,(dx,dz,L,w) in enumerate(((0,0,dai,.026),(.008,-.016,dai*.86,.022))):
            X=s*(x+dx); S_.append(([[X*.72,.15,z*.9+dz],[X*.98,.10,z+dz],[X*1.05,.04,z+dz+.004],[X*1.05,-.06,z+dz+.012],[X*.98,-.45*L-.04,z+dz+.03],[X*.95,-L,z+dz+.045]],[np.array([s*.8,.25,.6])]+[np.array([s*.8,0,.6])]*5,w,.01,'nhon',26))
    T.group('Toc mai',mat,S_,t6)
def duoi_ngua(T,t6,mat,c=(0,.178,-.085),dai=.42,w=.07,n=7):
    c=np.array(c,float); S_=[]; r=np.random.default_rng(3)
    for k in range(n):
        x=(k-(n-1)/2)/max(1,(n-1)/2); L=dai*(1-.18*abs(x)+r.uniform(-.05,.05)); z=-.07-.018*(1-x*x)
        pts=[c+[x*.006,0,0],c+[x*.018,.028,-.03],c+[x*.03,.01,z+.005],c+[x*.04,-.08,z-.005],c+[x*.045,-.5*L,z],c+[x*.04,-.8*L,z+.008],c+[x*.03,-L,z+.018]]; S_.append((pts,[np.array([x*.8,.6,-1]),np.array([x*.8,1,-.3]),np.array([x*.8,.7,-1])]+[np.array([x*.8,0,-1.])]*4,w*.62,.02,'nhon',24))
    T.group('Duoi ngua',mat,S_,t6)
def toc_xoa(T,t6,mat,dai=.5,n=9,r=(.088,.108)):  # toc xoa dai sau lung, them cho ban trung nien/gia
    S_=[]; g=np.random.default_rng(5)
    for k in range(n):
        a=np.pi+(k-(n-1)/2)/((n-1)/2)*1.25; m=np.array([math.sin(a),0,math.cos(a)]); b=np.array([m[0]*r[0],.06,-.029+m[2]*r[1]]); L=dai*(1+g.uniform(-.07,.05))
        pts=[b+[0,.06,0]-m*.004,b,b+[m[0]*.005,-.1,m[2]*.004],b+[m[0]*.006,-.25,-.012],b+[0,-.06-L*.75,-.01],b+[-m[0]*.01,-.06-L,0]]; S_.append((pts,[m]*6,.052,.014,'nhon',24))
    T.group('Toc xoa',mat,S_,t6)
# ---------- toc vuot sat dau
SO_C=np.array([0,.088,-.03]); SO_R=np.array([.1005,.109,.112])
def cung(u,phong=.006,n=12):   # u: danh sach huong dieu khien (bezier tren mat so)
    u=[np.array(a,float)/np.linalg.norm(a) for a in u]; P_=[];N_=[]
    for t in np.linspace(0,1,n):
        q=u
        while len(q)>1: q=[(1-t)*a+t*b for a,b in zip(q,q[1:])]
        m=q[0]/np.linalg.norm(q[0]); P_.append(SO_C+m*(SO_R+phong*(.35+.65*math.sin(math.pi*min(1,t*1.15+.1))))); k=m/SO_R; N_.append(k/np.linalg.norm(k))
    return P_,N_
def toc_vuot(T,t6,mat,dinh=(0,.2,-.055),xoa=True,mat2=None):
    """toc vuot nguoc het len bui cao"""
    e=(np.array(dinh)-SO_C)/SO_R; S_=[];B=[]; g=np.random.default_rng(1)
    for k in range(41):
        a=math.radians(-156+k*7.8); f=abs(math.degrees(a)); el=float(np.interp(f,[0,15,35,55,75,95,120,150],[.47,.46,.40,.20,.0,-.25,-.55,-.8]))
        s0=np.array([math.sin(a)*math.cos(el),math.sin(el),math.cos(a)*math.cos(el)]); mid=s0*.9+np.array([0,.6,0]); p,n=cung([s0,mid,e+np.array([math.sin(a)*.16,0,math.cos(a)*.1])],.006+.003*(k%2)); (B if mat2 and 50<f<95 and k%3==0 else S_).append((p,n,.018 if mat2 and 50<f<95 and k%3==0 else .03,.008,[(0,.04),(.1,.5),(.3,.95),(.6,1),(.85,.7),(1,.35)],24))
    T.group('Toc vuot',mat,S_,t6)
    if B: T.group('Toc bac',mat2,B,t6)
    if xoa:
        L=[]
        for s in(-1,1):
            b=SO_C+SO_R*[s*.86,.42,.5]; L.append(([b,b+[s*.008,-.02,.006],b+[s*.010,-.055,.006],b+[s*.004,-.095,.004]],[np.array([s*.8,.1,.6])]*4,.012,.004,'thon',None))
            b=SO_C+SO_R*[s*.2,.74,.68]; L.append(([b,b+[s*.012,.004,.012],b+[s*.03,-.025,.014],b+[s*.038,-.06,.004]],[np.array([s*.3,.2,1])]*4,.007,.003,'thon',None))
        T.group('Toc con',mat,L,t6)
def toc_re(T,t6,mat,dinh=(0,.045,-.13),xoa=True):
    """re ngoi giua, chai sat ve bui thap sau gay"""
    e=(np.array(dinh)-SO_C)/SO_R; S_=[]
    for s in(-1,1):
        for k in range(13):
            t=k/12; a=math.radians(31+t*112); s0=np.array([s*.02,math.sin(a),math.cos(a)]); w=1-t*.55; side=np.array([s*1.25*w,.62-t*.1,.62-t*1.25]); low=np.array([s*1.05*w,-.05+.25*t,-.15-.5*t]); p,n=cung([s0,side,low,e+np.array([s*.12*(1-t),.1*t,0])],.007+.003*(k%2),16); S_.append((p,n,.036,.008,[(0,.5),(.2,.95),(.5,1),(.85,.7),(1,.35)],26))
    for s in(-1,1):   # mai hien hai ben tran
        for k in range(6):
            t=k/5; a=math.radians(24+t*16); s0=np.array([s*.015,math.sin(a),math.cos(a)]); m1=np.array([s*.62,.34+t*.16,.86]); m2=np.array([s*1.05,.02+t*.16,.42]); m3=np.array([s*1.0,-.12+.1*t,-.45]); p,n=cung([s0,m1,m2,m3],.010-.0006*k,16); S_.append((p,n,.026,.007,[(0,.3),(.2,.9),(.5,1),(.85,.7),(1,.2)],24))
    T.group('Toc re',mat,S_,t6)
    if xoa:
        L=[]
        for s in(-1,1): b=SO_C+SO_R*[s*.84,.4,.55]; L.append(([b,b+[s*.01,-.025,.006],b+[s*.012,-.06,.006],b+[s*.003,-.1,.004]],[np.array([s*.8,.1,.6])]*4,.012,.004,'thon',None))
        T.group('Toc mai',mat,L,t6)
def bo_nhom(V,ten):   # bo het loc cua 1 mon toc
    i=V.idx(ten); q=parse(V.top[i][2]); e=[x for x in q if x[0]==3][0]; pay=parse(e[2]); g=[x for x in pay if x[0]==4][0]; G=parse(g[2]); G[0][2]=ser([x for x in parse(G[0][2]) if x[0]!=1]); H_=parse(G[1][2]); G[1][2]=ser([x for x in H_ if x[0]==4][:1]) ; g[2]=ser(G); e[2]=ser(pay); V.top[i][2]=ser(q)
    # nhom con lai: thu nho, giau trong dau
    def fn(p):
        if len(p)>=3 and p[0][0]==1 and p[1][0]==2 and p[2][0]==3 and all(x[1]==2 for x in p[:3]):
            a=P(p[0][2])
            if a and len(a)<=3 and all(x[1]==5 for x in a):
                p[0][2]=ser(vec((.0,-.09,-.02))); return True
    V.edit(i,fn)
# ---------- rau
FACE=np.load('mat.npz') if __import__('os').path.exists('mat.npz') else None
def tren_mat(x,y):
    q,no=FACE['q'],FACE['n']; d=np.hypot(q[:,0]-x,q[:,1]-y)+(q[:,2]<.03)*1; i=np.where(d<max(.012,d.min()+.003))[0]; i=i[q[i,2]>q[i,2].max()-.009]; w=1/(d[i]+.0015)**2; w/=w.sum(); n=(no[i]*w[:,None]).sum(0); p=(q[i]*w[:,None]).sum(0); p[0]=x; p[1]=y; return p,n/np.linalg.norm(n)
def rau(T,t6,mat,kieu,dai=1.):
    S_=[]; A=np.array; g=np.random.default_rng(2)
    def ria(L,w,cup,day=.006):
        for s in(-1,1):
            P_=[];N_=[]
            for t in np.linspace(0,1,7):
                x=s*(.0025+.030*min(1,t*1.5)); y0=-.0045-.006*t*t; p,n=tren_mat(x,max(y0-.012*max(0,t-.5),-.04)); q=p+n*.0025+A([0,-cup*max(0,t-.45)*L,.002]); P_.append(q);N_.append(n)
            S_.append((P_,N_,w,day,'thon',None))
    def cam(L,w,n=5,rong=.016,nhon=True):
        for k in range(n):
            u=(k-(n-1)/2)/max(1,(n-1)/2); b,nn=tren_mat(u*rong,-.043+.004*abs(u)); b=b+nn*.001; l=L*(1-.28*abs(u))*(1+g.uniform(-.04,.04))
            S_.append(([b+A([0,.006,-.002]),b+A([0,-.25*l,.008]),b+A([-u*rong*.25,-.6*l,.007]),b+A([-u*rong*(.75 if nhon else .2),-l,.0])],[A([u*.6,0,1.])]*4,w,.011,'chop' if nhon else 'nhon',20))
    def ham(L,w=.016,n=13,y=-.02,kin=True):   # rau quai nón ngan theo ham
        for k in range(n):
            u=(k-(n-1)/2)/((n-1)/2); x=.066*np.sin(u*1.12); yy=-.043+.034*abs(u)**2.2; b,nn=tren_mat(x,yy); nn2=nn*A([1,.2,1]); S_.append(([b+nn*.0005+A([0,.016,0]),b+nn*.003,b+nn*.004+A([-x*.06,-.5*L-.006,0]),b+nn*.002+A([-x*.15,-L-.01,-.002])],[nn2]*4,w,.006,'nhon',16))
    k=kieu
    if k=='de': ria(.045,.007,.5,.004); cam(.075*dai,.014,5,.009)
    if k=='ngan': ria(.02,.0085,.15); cam(.028*dai,.013,5,.018,False)
    if k=='quainon': ria(.02,.009,.15); ham(.014*dai); cam(.024*dai,.014,5,.02,False)
    if k=='bachom': ria(.11*dai,.0075,.8,.004); cam(.13*dai,.014,5,.01)
    if k=='ria': ria(.02,.0085,.1)
    if k=='rialua': ria(.03,.0045,.3,.003)
    if k=='dai': ria(.12*dai,.012,.75); cam(.24*dai,.024,7,.026); ham(.05*dai,.018,11)
    if k=='muot': ria(.06*dai,.01,.6); cam(.15*dai,.022,7,.024); ham(.02*dai,.016,11)
    T.group('Rau '+k,mat,S_,t6)
# ---------- mat / da
def da_mat(V,nhan=0,stub=0,nhan_co=0,ma_hop=0,phan=None,do=0,mau=None):
    i=V.idx('N00.MouthLine'); im=img(V,i); S=im.size[0]; k4=Image.new('L',(2048,2048),0); d=ImageDraw.Draw(k4)
    def ln(pts,w,a):
        for s in(0,1):
            q=[((1024-x if s else x)*2,y*2) for x,y in pts]
            for z in range(len(q)-1):
                t=z/(len(q)-1); ww=w*2*(1-.75*abs(t*2-.9)); d.line([q[z],q[z+1]],fill=int(a),width=max(2,int(ww)))
    cv=lambda p0,p1,p2,n=14:[((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,n)]
    if nhan>0:
        a=min(255,90+60*nhan)
        ln(cv((462,690),(425,715),(408,768)),5,a); ln(cv((305,604),(345,625),(398,606)),4,a*.8)
        if nhan>=1.5: ln(cv((262,560),(245,566),(228,578)),4,a*.8); ln(cv((262,548),(244,546),(226,548)),4,a*.7); ln(cv((420,345),(470,335),(512,338)),4,a*.8); ln(cv((395,385),(460,374),(512,378)),4,a*.8)
        if nhan>=2.3: ln(cv((400,300),(460,290),(512,293)),4,a*.8); ln(cv((312,618),(350,645),(400,622)),4,a*.8); ln(cv((430,800),(415,815),(410,845)),4,a*.8); ln(cv((265,574),(248,586),(235,600)),4,a*.7); ln(cv((330,690),(318,730),(330,775)),4,a*.6); ln(cv((488,440),(492,470),(486,500)),4,a*.8)
        if nhan>=3: ln(cv((360,420),(440,408),(512,412)),4,a*.8); ln(cv((290,660),(280,710),(296,760)),4,a*.6); ln(cv((345,640),(352,690),(345,730)),4,a*.5); ln(cv((470,800),(490,812),(512,812)),4,a*.7)
    ar=np.asarray(k4.filter(ImageFilter.GaussianBlur(1.6)).resize((1024,1024),Image.LANCZOS)).astype(float)
    y,x=np.mgrid[0:1024,0:1024]; lay=np.zeros((1024,1024,4)); lay[...,:3]=105; lay[...,3]=ar
    if ma_hop:
        m=sum(np.exp(-(((x-cx)/52)**2+((y-745)/95)**2)) for cx in(300,724)); lay[...,3]=np.maximum(lay[...,3],38*ma_hop*m)
    if stub:
        r=np.random.default_rng(4); jaw=np.clip((y-715)/70,0,1)*np.clip((960-y)/60,0,1)*np.clip((np.hypot(x-512,(y-700)*1.0)-70)/60,0,1)*np.clip((330-abs(x-512))/60,0,1); ria=np.exp(-((y-742)/13)**2)*np.exp(-((x-512)/75)**4)
        m=np.maximum(jaw,ria); dots=(r.random((1024,1024))<.22)*1.; dots=np.asarray(Image.fromarray((dots*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)))/255.; al=m*(35+150*dots)*stub
        up=al>lay[...,3]; lay[up,:3]=22; lay[...,3]=np.maximum(lay[...,3],np.clip(al,0,235))
    if stub: setc(V,i,cols(V,i)[-1],hx('#43322b')); lay[...,:3][lay[...,0]>60]=125
    L=Image.fromarray(lay.clip(0,255).astype('uint8'),'RGBA'); base=im.resize((1024,1024)); L.alpha_composite(base); V.setpng(i,0,L)
def da(V,c3):
    for i in(V.idx('N00.BodySkin'),V.idx('N00.FaceSkin'),V.idx('N00.NoseLighting')):
        k=cols(V,i)
        for idb,c in zip(k[-3:],c3): setc(V,i,idb,hx(c))
DA={'trang':None,'tai':('#c9a57a','#ecd3ac','#f5e6c8'),'hongdo':('#dd907c','#f6cbb8','#fadccc'),'ngam':('#c58e6c','#e6bd98','#efcfae'),'sam':('#b17a58','#d3a27c','#deb391'),'vang':('#cfae6c','#ead79c','#f2e4b4'),'do':('#d98d78','#f0bba6','#f6cdb9'),'hong':('#e9a795','#f9dccd','#fdeade'),'nhot':('#dcc9c0','#f5ece6','#fcf6f2'),'gia':('#d3a487','#ecceb4','#f4dfca'),'lanh':('#e2b49c','#f5e2d3','#fbefe4')}
def giay_phep(V,ten):   # ai cung dung, thuong mai (doanh nghiep), cho sua + phan phoi lai
    for e in V.top:
        if e[0]==6:
            q=parse(e[2]); m=[x for x in q if x[0]==2][0]; m[2]=ser([M(1,[S(1,ten)]),M(3,[S(1,'phim-3d')]),[7,2,b''],[8,0,2],[11,0,2],[15,0,1],[16,0,2]]); e[2]=ser(q)
def bien_the(ma,ten,goc,ao=None,ao_shape=None,dai=None,vet=False,mat=None,muoi=False,nhan=0,dau=None,mat_mau=None,bo=(),cao=None):   # copy nguyen nhan vat, chi doi ao (giu mat, toc, dang ao)
    V=Vroid(TAM+goc+'.vroid'); bl=V.t['Common.AdditionalClothingTemplate']
    if mat: V.param(**mat)
    if ao_shape: V.shape(V.idx('N00.Onepiece'),**ao_shape)
    if ao:
        d_=vai.dai(*(dai or ('#54403a',))); a=vai.ao(**ao); a.alpha_composite(d_); V.setpng(V.idx('N00.Onepiece'),0,a); V.setpng(bl[0],0,d_); V.setpng(bl[1],0,Image.new('RGBA',(2048,2048),(0,0,0,0)))
    if vet:
        for i in(bl[2],):
            im=img(V,i); W_,H_=im.size; lay=Image.new('RGBA',im.size,(0,0,0,0)); dr=ImageDraw.Draw(lay); r=np.random.default_rng(6)
            for cx in(.14,.36,.62,.86):
                for cy in(.5,.66):
                    for _ in range(22): x,y,q=(cx+r.normal(0,.025))*W_,(cy+r.normal(0,.022))*H_,r.uniform(.002,.010)*W_; dr.ellipse([x-q,y-q,x+q,y+q*1.3],fill=(88,34,28,165))
            al=im.split()[3]; im=Image.alpha_composite(im,lay.filter(ImageFilter.GaussianBlur(W_/900))); im.putalpha(al); V.setpng(i,0,im)
    g=lambda c,b=None:them_mat(V,hx(c),hx(b or c))
    if cao: V.param(figureHeightMale=(178.1-cao)/15.6*.2863)
    if mat_mau:
        i=V.idx('N00.IrisPosition'); [setc(V,i,c,hx(mat_mau)) for c in cols(V,i)[-2:]]
    if nhan: da_mat(V,nhan=nhan)
    if muoi:   # lam muoi than tren ma, mui, tran
        i=V.idx('N00.MouthLine'); im=img(V,i).resize((1024,1024)); lay=Image.new('RGBA',(1024,1024),(0,0,0,0)); dr=ImageDraw.Draw(lay); r=np.random.default_rng(9)
        for cx,cy,n,s_ in((330,650,16,26),(705,690,12,22),(560,350,10,20),(520,575,5,10),(600,850,8,16)):
            for _ in range(n): x,y,q=cx+r.normal(0,s_),cy+r.normal(0,s_*.55),r.uniform(5,17); dr.ellipse([x-q*1.5,y-q*.7,x+q*1.5,y+q*.7],fill=(62,54,48,105))
        lay=lay.filter(ImageFilter.GaussianBlur(3.5)); lay.alpha_composite(im); V.setpng(i,0,lay)
    for n in bo: bo_nhom(V,n)
    if dau: T=Toc(); t6=tmpl6(V); dau(T,t6,g); gan(V,T)
    giay_phep(V,ten); V.save(TAM+ma+'.vroid'); return V
def dung(ma,ten,mau='kho2',cao=170,da_='trang',toc='#2e2d33',bong='#5a5c68',ao=None,ao_shape=None,quan=None,giay='#2c2724',giay_shape=None,dai=None,mat=None,long_may=None,long_may_to=0,mat_mau=None,nu=False,dau=None,bo_mai=False,skin=None,lo_tay=False,body=None,luu=None,tat=None,mai=None,bo_sau=False):
    V=Vroid(TAM+mau+'.vroid'); g=lambda c,b=None:them_mat(V,hx(c),hx(b or c))
    V.param(figureHeightMale=(178.1-cao)/15.6*.2863) if cao<=178 else V.param(figureHeightMale=0,wholeBodyScaleMag=(cao-178.1)/178.1*2)
    if body: V.param(**body)
    if mat: V.param(**mat)
    if nu: V.param(baseMale=0,faceMale=0)
    if DA[da_]: da(V,DA[da_])
    mau_toc(V,hx(toc),hx(bong)); i=V.idx('N00.BaseHair'); setc(V,i,cols(V,i)[-1],hx(toc))
    i=V.idx('N00.EyebrowTexture'); setc(V,i,cols(V,i)[-1],hx(long_may or toc))
    if long_may_to: V.param(eyebrowSizeY=long_may_to)
    if mat_mau:
        i=V.idx('N00.IrisPosition'); [setc(V,i,c,hx(mat_mau)) for c in cols(V,i)[-2:]]
    da_mat(V,**(skin or {}))
    da_i=vai.dai(*(dai or ('#54403a',))); ai=vai.ao(**ao); ai.alpha_composite(da_i); i=V.idx('N00.Onepiece'); V.setpng(i,0,ai); sh=dict(UnderShort=0,UnderStretch=0); sh.update(ao_shape or {}); V.shape(i,**sh)
    bl=V.t['Common.AdditionalClothingTemplate']; V.setpng(bl[0],0,da_i)
    V.setpng(bl[1],0,Image.new('RGBA',(2048,2048),(0,0,0,0)))
    b=dict((k,v) for k,v in sh.items() if k in('AllVolume','WestThin00','WestThin01','WestThin02','WestThin03','WestThin04','WaistFlat'))
    if 'AllVolume' in b: V.shape(bl[0],AllVolume=b['AllVolume']+22)
    V.setpng(bl[2],0,vai.quan(**(quan or dict(mau='#60564e'))))
    i=V.idx('N00.Shoes'); V.setpng(i,0,vai.giay(giay)); 
    if giay_shape: V.shape(i,**giay_shape)
    if lo_tay:
        for i in V.t['Common.AdditionalClothingSkinAlphaMask'][1:2]:
            m=np.asarray(img(V,i)).copy(); s=m.shape[0]; h=int(s*.485); m[:h,:int(s*.235)]=255; m[:h,int(s*.765):]=255; V.setpng(i,0,Image.fromarray(m))
    if quan and quan.get('ung') or tat:
        i=V.idx('N00.InnerBottom'); m=np.asarray(img(V,i)).copy(); m[np.asarray(Image.open('chan.png').resize((m.shape[1],m.shape[0])))>128]=(128,128,128,255); V.setpng(i,0,Image.fromarray(m)); k=cols(V,i); [setc(V,i,c,hx(tat or quan['ung'])) for c in k[-1:]]; 
        if quan and quan.get('ung'): V.shape(bl[2],ShoesOut=100)
    if bo_mai: bo_nhom(V,'N00.HairFront')
    if bo_sau: bo_nhom(V,'N00.HairBack')
    if mai:
        V2=Vroid(TAM+mai+'.vroid'); a_,b_=V.idx('N00.HairFront'),V2.idx('N00.HairFront'); q=parse(V.top[a_][2]); q2=parse(V2.top[b_][2]); [x for x in q if x[0]==3][0][2]=[x for x in q2 if x[0]==3][0][2]; V.top[a_][2]=ser(q)
    T=Toc(); t6=tmpl6(V); dau(T,t6,g); gan(V,T)
    giay_phep(V,ten)
    V.save(luu or TAM+ma+'.vroid'); return V
