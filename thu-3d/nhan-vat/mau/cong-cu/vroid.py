import zipfile,struct,re,io
from pb import parse,ser
def P(v):
    if not v or v[:4]==b'\x89PNG': return None
    try: p=parse(v)
    except Exception: return None
    return p if p and ser(p)==v else None
F=lambda x: struct.pack('<f',x)
class Vroid:
    def __init__(s,path):
        s.z=zipfile.ZipFile(path); s.top=parse(s.z.read('v1model/data.bin'))
        s.t={}
        for i,(f,w,v) in enumerate(s.top):
            if f==4:
                n=[c for a,_,c in parse(v) if a==2][0].decode().split('Type.')[1]
                s.t.setdefault(n,[]).append(i)
    def idx(s,n,k=0): return s.t[n][k]
    def _walk(s,v,fn,d=0):
        p=P(v)
        if p is None or d>18: return v
        if fn(p): return ser(p)
        ch=False
        for e in p:
            if e[1]==2 and len(e[2])>1:
                n=s._walk(e[2],fn,d+1)
                if n is not e[2] and n!=e[2]: e[2]=n; ch=True
        return ser(p) if ch else v
    def edit(s,i,fn): s.top[i][2]=s._walk(s.top[i][2],fn)
    def scan(s,i,cb,v=None,d=0):
        p=P(s.top[i][2] if v is None else v)
        if p is None or d>18: return
        cb(p)
        for e in p:
            if e[1]==2 and len(e[2])>1: s.scan(i,cb,e[2],d+1)
    def param(s,**kw):   # ten tham so thuong -> gia tri
        for n,val in kw.items():
            hit=[0]
            def fn(p):
                if p[0][:2]==[1,2] and p[0][2]==n.encode() and len(p)<=2 and all(e[0] in(1,2) for e in p) and (len(p)==1 or p[1][1]==5):
                    p[:]=[p[0]]+([[2,5,F(val)]] if val else []); hit[0]+=1; return True
            for n2,ix in s.t.items():
                for i in ix: s.edit(i,fn)
            if not hit[0]: print('!! khong thay',n)
    def ids(s,i):   # ten BlendShape -> id
        r={}
        def cb(p):
            if p[0][:2]==[1,2] and p[0][2].startswith(b'BlendShape.') and len(p)==2 and p[1][0]==2 and p[1][1]==2:
                q=P(p[1][2]); 
                if q and q[0][0]==1 and len(q[0][2])==40: r[p[0][2].decode().split('.')[-1]]=q[0][2]
        s.scan(i,cb); return r
    def shapes(s,i):
        r=s.ids(i); out={}
        def cb(p):
            if len(p)>=2 and p[0][:2]==[1,2] and len(p[0][2])==40 and p[1][0]==2 and p[1][2]==b'' and (len(p)==2 or p[2][1]==5):
                for k,v in r.items():
                    if v==p[0][2]: out[k]=struct.unpack('<f',p[2][2])[0] if len(p)>2 else 0
        s.scan(i,cb); return out
    def shape(s,i,**kw):
        r=s.ids(i)
        for k,val in kw.items():
            idb=r[k]; hit=[0]
            def fn(p):
                if len(p)>=2 and p[0][:2]==[1,2] and p[0][2]==idb and p[1][0]==2 and p[1][2]==b'' and (len(p)==2 or (p[2][0]==3 and p[2][1]==5)):
                    p[:]=p[:2]+([[3,5,F(val)]] if val else []); hit[0]+=1; return True
            s.edit(i,fn)
            if not hit[0]: print('!! shape',k)
    def matcolors(s,i):  # [(ten mau, id, rgba)]
        names={};vals={}
        def cb(p):
            if p[0][:2]==[1,2] and len(p)==2 and p[1][1]==2 and p[0][2] in(b'Color',b'ShadeColor',b'EmissionColor',b'OutlineColor',b'RimColor'):
                m=re.search(rb'\n\(([0-9a-f]{40})',p[1][2]); 
                if m: names.setdefault(m[1],p[0][2].decode())
            if len(p)==3 and p[0][:2]==[1,2] and len(p[0][2])==40 and p[2][0]==3 and p[2][1]==2:
                q=P(p[2][2])
                if q and all(e[1]==5 and e[0]<=4 for e in q):
                    d={e[0]:struct.unpack('<f',e[2])[0] for e in q}; vals[p[0][2]]=tuple(round(d.get(k,0),3) for k in(1,2,3,4))
        s.scan(i,cb); return [(names.get(k,'?'),k,v) for k,v in vals.items()]
    def color(s,i,idb,rgba):
        def fn(p):
            if len(p)==3 and p[0][:2]==[1,2] and p[0][2]==idb and p[2][0]==3 and p[2][1]==2:
                p[2][2]=ser([[k+1,5,F(c)] for k,c in enumerate(rgba) if c]); return True
        s.edit(i,fn)
    def pngs(s,i):
        r=[]
        def cb(p):
            for e in p:
                if e[1]==2 and e[2][:4]==b'\x89PNG': r.append(e[2])
        s.scan(i,cb); return r
    def setpng(s,i,k,im):
        if not isinstance(im,bytes):
            b=io.BytesIO(); im.save(b,'PNG',optimize=True); im=b.getvalue()
        c=[0]
        def fn(p):
            h=False
            for e in p:
                if e[1]==2 and e[2][:4]==b'\x89PNG':
                    if c[0]==k: e[2]=im; h=True
                    c[0]+=1
            return h
        s.edit(i,fn)
    def save(s,path):
        with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as o:
            for n in s.z.namelist(): o.writestr(n, ser(s.top) if n=='v1model/data.bin' else s.z.read(n))
