# suatay.py <thu muc nhan-vat> <ma>... : tay ao bi teo/tut khoi canh tay -> nan lai om co tay (giu luoi, chi doi vi tri + phap tuyen)
import sys,json,struct,warnings,numpy as np; warnings.filterwarnings('ignore')
from dotay import doc
T=np.array([-0.40,-0.36,-0.30,-0.20,0.06])
DICH=dict(y0=[-.084,-.066,-.050,-.036,-.033],y1=[.038,.042,.044,.042,.039],z0=[-.045,-.052,-.050,-.044,-.040],z1=[.064,.054,.050,.046,.045])
for ma in sys.argv[2:]:
    p=f'{sys.argv[1]}/{ma}.vrm'; raw=open(p,'rb').read(); n=struct.unpack('<I',raw[12:16])[0]; g,W,h=doc(p); he=0.93 if ma.startswith(('nu','chu-su','de-tu-huyen-dao-nu')) else 1.0
    xong=set()
    for me in g.j['meshes']:
        for pr in me['primitives']:
            if 'Tops' not in g.j['materials'][pr['material']]['name']: continue
            a=pr['attributes']; PA=g.acc(a['POSITION']); NA=g.acc(a['NORMAL']); I=np.unique(g.acc(pr['indices']))
            for side in ('left','right'):
                U=W[h[side+'UpperArm']][:3,3]; B=W[h[side+'Hand']][:3,3]; ax=(B-U)/np.linalg.norm(B-U)
                P=np.array(PA[I],float); X=P-B; t=X@ax; k=(t>-0.40)&(P[:,0]*B[0]>0)&(np.linalg.norm(X-np.outer(t,ax),axis=1)<0.13)
                if k.sum()<50: continue
                if (a['POSITION'],side) in xong: continue
                xong.add((a['POSITION'],side)); ts=np.arange(-0.40,0.07,0.01); nguon={}
                for ten,c,f in (('y0',1,np.min),('y1',1,np.max),('z0',2,np.min),('z1',2,np.max)):
                    v=np.array([f(X[k&(np.abs(t-s)<0.02),c]) if (k&(np.abs(t-s)<0.02)).sum()>5 else np.nan for s in ts]); ok=~np.isnan(v); v=np.interp(ts,ts[ok],v[ok]); nguon[ten]=np.convolve(np.pad(v,1,'edge'),[.25,.5,.25],'valid')
                i=I[k]; tk=t[k]; w=np.clip((tk+0.40)/0.05,0,1); w=w*w*(3-2*w); moi=P[k].copy(); N=np.array(NA[i],float)
                for c,x in ((1,'y'),(2,'z')):
                    s0=np.interp(tk,ts,nguon[x+'0']); s1=np.interp(tk,ts,nguon[x+'1']); d0=np.interp(tk,T,DICH[x+'0'])*he; d1=np.interp(tk,T,DICH[x+'1'])*he
                    u=np.clip((X[k,c]-s0)/np.maximum(s1-s0,.004),0,1); v=d0+u*(d1-d0); moi[:,c]=B[c]+X[k,c]*(1-w)+v*w; N[:,c]/=1+w*((d1-d0)/np.maximum(s1-s0,.004)-1)
                PA[i]=moi; NA[i]=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-6)
            # lam muot (Taubin) + tinh lai phap tuyen cho phan da nan
            F=g.acc(pr['indices']).reshape(-1,3).astype(int); Pd=np.array(PA,float); _,R=np.unique(np.round(Pd,5),axis=0,return_inverse=True); R=R.ravel(); n0=R.max()+1; C=np.zeros((n0,3)); C[R]=Pd
            sua=np.zeros(n0)
            for side in ('left','right'):
                U=W[h[side+'UpperArm']][:3,3]; B=W[h[side+'Hand']][:3,3]; ax=(B-U)/np.linalg.norm(B-U); X=C-B; t=X@ax; q=(t>-0.40)&(C[:,0]*B[0]>0)&(np.linalg.norm(X-np.outer(t,ax),axis=1)<0.13); sua=np.maximum(sua,np.where(q,np.clip((t+0.40)/0.06,0,1)*np.clip((0.0-t)/0.03,0,1),0))
                sua2=locals().get('sua2',np.zeros(n0)) if side=='right' else np.zeros(n0); sua2=np.maximum(sua2,np.where(q,np.clip((t+0.40)/0.05,0,1),0))
            f=R[F]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,2]!=f[:,0])]; e=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1),axis=0); dem=np.bincount(e.ravel(),minlength=n0)
            for lan in range(12):
                for lam in (0.5,-0.52):
                    tb=np.zeros_like(C); np.add.at(tb,e[:,0],C[e[:,1]]); np.add.at(tb,e[:,1],C[e[:,0]]); C+=lam*(sua*(dem>0))[:,None]*(tb/np.maximum(dem,1)[:,None]-C)
            for side in ('left','right'): # cang tay chi 1 lop vai: ep ve mat ong dich, het that eo
                U=W[h[side+'UpperArm']][:3,3]; B=W[h[side+'Hand']][:3,3]; ax=(B-U)/np.linalg.norm(B-U); X=C-B; t=X@ax; q=(C[:,0]*B[0]>0)&(np.linalg.norm(X-np.outer(t,ax),axis=1)<0.13)
                w=np.where(q,np.clip((t+.34)/.06,0,1)*np.clip((-.05-t)/.03,0,1),0); d=[np.interp(t,T,DICH[x])*he for x in ('y0','y1','z0','z1')]; cy,cz,hy,hz=(d[0]+d[1])/2,(d[2]+d[3])/2,(d[1]-d[0])/2,(d[3]-d[2])/2
                u=(X[:,1]-cy)/hy; v=(X[:,2]-cz)/hz; rho=np.maximum(np.hypot(u,v),1e-4); k2=1+w*(np.clip(rho,.97,1.04)/rho-1); C[:,1]=np.where(w>0,B[1]+cy+u*k2*hy,C[:,1]); C[:,2]=np.where(w>0,B[2]+cz+v*k2*hz,C[:,2])
            no=np.cross(C[f[:,1]]-C[f[:,0]],C[f[:,2]]-C[f[:,0]]); vn=np.zeros_like(C); [np.add.at(vn,f[:,i],no) for i in range(3)]; vn/=np.maximum(np.linalg.norm(vn,axis=1,keepdims=True),1e-9)
            doi=np.zeros(len(PA),bool); doi[I]=True; doi&=(sua2[R]>0); PA[doi]=C[R[doi]]; ww=sua2[R[doi]][:,None]; nn=np.array(NA[doi],float)*(1-ww)+vn[R[doi]]*ww; NA[doi]=nn/np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-6)
            ac=g.j['accessors'][a['POSITION']]; ac['min']=[float(x) for x in PA.min(0)]; ac['max']=[float(x) for x in PA.max(0)]
    js=json.dumps(g.j,ensure_ascii=False,separators=(',',':')).encode(); js+=b' '*(-len(js)%4); b=bytes(g.b); out=struct.pack('<III',0x46546c67,2,12+8+len(js)+8+len(b))+struct.pack('<II',len(js),0x4e4f534a)+js+struct.pack('<II',len(b),0x4e4942)+b
    open(p,'wb').write(out); print(ma,'nan xong',len(xong))
