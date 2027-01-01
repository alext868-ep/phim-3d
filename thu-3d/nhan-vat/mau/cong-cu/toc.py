# sinh loc toc / rau / mu / tram cho VRoid
from vroid import *; import uuid,hashlib,math,numpy as np
S=lambda f,b:[f,2,b if isinstance(b,bytes) else b.encode()]
M=lambda f,l:[f,2,ser(l)]
fl=lambda f,v:[f,5,F(v)]
def vec(v): return [fl(i+1,c) for i,c in enumerate(v)]
nid=lambda: uuid.uuid4().hex
CURVES={'deu':[(0,1),(1,1)],'bau':[(0,0.02),(.06,.45),(.18,.78),(.35,.97),(.5,1),(.65,.97),(.82,.78),(.94,.45),(1,.02)],
 'nhon':[(0,.55),(.25,.95),(.5,.9),(.8,.5),(1,0.0)],'thon':[(0,.9),(.3,1),(.7,.75),(1,0.05)],'la':[(0,0.1),(.3,.8),(.55,1),(.8,.7),(1,0)],'chop':[(0,1),(.5,.8),(1,.05)]}
class Toc:
    """gom nhieu nhom loc; moi nhom co vat lieu rieng"""
    def __init__(s): s.curves=[]; s.groups=[]
    def curve(s,c):
        i=nid(); pts=CURVES[c] if isinstance(c,str) else c
        s.curves.append(M(8,[S(1,i),M(2,[M(1,[S(1,'Hair Width Curve')])]),M(3,[M(1,[fl(1,x),fl(2,y)]) for x,y in pts]+[[2,0,100],fl(3,.01)])])); return i
    def strand(s,pts,nor,w,t,c,seg=None,k=1):
        O_=np.array([0,.009,.0245]); pts=[np.asarray(p,float)+O_ for p in pts]   # goc toa do nhom toc lech so voi xuong dau (do thuc te)
        body=[S(1,nid()),S(2,b''),
          M(3,[M(2,[M(1,[fl(1,2.99)]),M(2,[fl(1,0)]),M(3,[fl(1,.5)])]),
               M(3,[M(3,[fl(1,w)]),M(4,[fl(1,t)])]+([M(7,[[1,0,seg]])] if seg else [])+[S(8,b''),M(9,[S(1,s.curve(c))])])])]
        for p,n in zip(pts,nor): body.append(M(4,[M(1,vec(p)),M(2,vec(n)),M(3,vec((.1,.1)))]))
        body+=[[6,0,1],M(7,[M(2,[S(1,f'Model.HairEditor.BrushHairStrandIndexed:{k}')]),S(4,f'Brush Hair Strand {k}')])]
        return M(5,[S(1,nid()),S(2,b''),M(3,[M(1,body)])])
    def group(s,name,mat,strands,tmpl6):
        g=[S(1,nid()),S(2,b''),S(3,'J_Bip_C_Head'),
           M(4,[M(2,[fl(1,1.8)]),M(3,[fl(3,1),fl(4,1),[7,0,20],S(9,s.curve('deu'))]),M(4,[fl(1,.1),fl(2,.0)]),M(5,[S(2,mat)])])]
        for k,(pts,nor,w,t,c,seg) in enumerate(strands,1): g.append(s.strand(pts,nor,w,t,c,seg,k))
        g.append([6,2,tmpl6]); g+=[[8,0,1],[9,0,1],M(10,[M(2,[S(1,'Model.HairEditor.BrushHairGroupIndexed:%d'%(len(s.groups)+1))]),S(4,name)])]
        s.groups.append(M(4,[M(1,g)]))
def them_mat(V,rgb,hl,png=None,shade=None):
    """nhan ban vat lieu toc chung voi mau moi, tra ve id"""
    q=parse(V.top[2][2]); f2=[e for e in q if e[0]==2][0]; f5=[e for e in q if e[0]==5][0]; f6=[e for e in q if e[0]==6][0]
    T=parse(f2[2]); E5=parse(f5[2]); I=parse(f6[2])
    old=[e for e in E5 if e[0]==9 and b'a1979d8b222ec9389781d225b3fac866f475726a' in e[2]][0]
    tag=nid(); ren=lambda b:re.sub(rb'(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f.])',lambda m:hashlib.sha1(m[0]+tag.encode()).hexdigest().encode(),b)
    ids=set(re.findall(rb'[0-9a-f]{40}',old[2])); ent={}
    for e in T:
        if e[1]==2:
            p=P(e[2])
            if p and p[0][:2]==[1,2] and len(p[0][2])==40: ent[p[0][2]]=e
    todo=list(ids); seen=set()
    while todo:
        k=todo.pop()
        if k in seen or k not in ent: continue
        seen.add(k); todo+=re.findall(rb'[0-9a-f]{40}(?!\.)',ent[k][2])
    MAIN=b'eb750c48563506aba33dbfe8b202bbfce17c5247'; HL=b'c1f19a4b28514d0c8319d208b06da38ed46a5fa9'; SH=b'2af0091efc9e018aabc4155864dd1e64f0a5717d'
    new=[]
    for e in list(T):
        p=P(e[2]) if e[1]==2 else None
        if p and p[0][:2]==[1,2] and p[0][2] in seen:
            k=p[0][2]
            for nm,c in((MAIN,rgb),(HL,hl),(SH,shade)):
                if k==nm and c is not None: p[2][2]=ser([fl(i+1,x) for i,x in enumerate(list(c)+[1.])])
            new.append([e[0],2,ren(ser(p))])
    T+=new; T.sort(key=lambda e:e[0])
    E5.insert(E5.index(old)+1,[9,2,ren(old[2])])
    for e in list(I):
        p=P(e[2])
        if p[0][2] in(b'5e7d4a3a53df8a1901026644f7d5a368b474d0a8',b'fa18552f3bac517ed66b10735ce66a6d35e611e8'):
            if png and p[0][2][:2]==b'5e': p[1][2]=png
            I.append([1,2,ren(p[0][2]) and ser([[1,2,ren(p[0][2])],p[1]])])
    f2[2]=ser(T); f5[2]=ser(E5); f6[2]=ser(I); V.top[2][2]=ser(q)
    return ren(b'a1979d8b222ec9389781d225b3fac866f475726a').decode()
def mau_toc(V,rgb,hl):
    def st(i,idb,c):
        def fn(p):
            if p[0][:2]==[1,2] and p[0][2]==idb and p[-1][0]==3 and p[-1][1]==2 and len(p)<=3:
                p[-1][2]=ser([fl(k+1,x) for k,x in enumerate(list(c)+[1.])]); return True
        V.edit(i,fn)
    st(2,b'eb750c48563506aba33dbfe8b202bbfce17c5247',rgb); st(2,b'c1f19a4b28514d0c8319d208b06da38ed46a5fa9',hl)
def gan(V,toc):
    """thay HairTied bang cac nhom tu sinh"""
    i=V.idx('N00.HairTied'); q=parse(V.top[i][2]); e=[x for x in q if x[0]==3][0]; pay=parse(e[2])
    a=[x for x in pay if x[0]==2][0]; A=[x for x in parse(a[2]) if x[0]!=8]+toc.curves; A.sort(key=lambda x:x[0]); a[2]=ser(A)
    g=[x for x in pay if x[0]==4][0]; G=parse(g[2])
    J=[x for x in parse(G[0][2]) if x[0]!=1]; G[0][2]=ser(J)
    g[2]=ser([G[0],M(2,[x for x in toc.groups])]); e[2]=ser(pay); V.top[i][2]=ser(q)
def tmpl6(V):
    i=V.idx('N00.HairTied'); r=[]
    def cb(p):
        d={x[0] for x in p}
        if {3,4,5,6,8,9,10}<=d:
            z=[x for x in p if x[0]==6][0]; q=P(z[2]); r.append(q)
    V.scan(i,cb); q=r[0]; 
    q[-1][2]=ser([M(1,vec((0,.0001,0))),M(2,vec((0,0,0,1.))),M(3,vec((1,1,1.)))])
    return ser(q)
# ---- hinh
def ong(c0,c1,n=6,nor=None):
    c0,c1=np.array(c0,float),np.array(c1,float); d=(c1-c0)/np.linalg.norm(c1-c0)
    nr=np.array(nor if nor is not None else (np.cross(d,[1,0,0]) if abs(d[0])<.9 else [0,0,1.])); nr=nr/np.linalg.norm(nr)
    return [c0+(c1-c0)*t for t in np.linspace(0,1,n)],[nr]*n
def vong(c,rx,rz,y,t0=0,t1=360,n=24,tilt=0,out=True):
    c=np.array(c,float); P_=[];N_=[]
    for a in np.radians(np.linspace(t0,t1,n)):
        d=np.array([math.sin(a)*rx,0,math.cos(a)*rz]); P_.append(c+d+[0,y+tilt*math.cos(a),0]); m=np.array([math.sin(a)/rx,0,math.cos(a)/rz]); N_.append(m/np.linalg.norm(m))
    return P_,N_
