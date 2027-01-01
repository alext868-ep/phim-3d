import sys,json,struct,numpy as np,glob,os
CT={5121:('B',1),5123:('H',2),5125:('I',4),5126:('f',4)}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class G:
    def __init__(s,p):
        b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; s.j=json.loads(b[20:20+n]); s.b=bytearray(b[28+n:])
    def acc(s,i):
        a=s.j['accessors'][i]; v=s.j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); c,z=CT[a['componentType']]; n=NC[a['type']]; st=v.get('byteStride') or z*n
        return np.ndarray((a['count'],n),dtype='<'+{'B':'u1','H':'u2','I':'u4','f':'f4'}[c],buffer=s.b,offset=o,strides=(st,z))
    def the(s):
        N=s.j['nodes']; W=[None]*len(N)
        def q(n):
            x,y,z,w=n.get('rotation',[0,0,0,1]); R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])*np.array(n.get('scale',[1,1,1])); M=np.eye(4); M[:3,:3]=R; M[:3,3]=n.get('translation',[0,0,0]); return M
        def d(i,P):
            W[i]=P@q(N[i]); [d(c,W[i]) for c in N[i].get('children',[])]
        for r in s.j['scenes'][0]['nodes']: d(r,np.eye(4))
        return W
def doc(p):
    g=G(p); W=g.the(); h=(g.j['extensions'].get('VRMC_vrm') or {}).get('humanoid',{}).get('humanBones'); 
    if not h: return g,W,None
    return g,W,{k:v['node'] for k,v in h.items()}
if __name__=='__main__':
    for p in sys.argv[1:]:
        g,W,h=doc(p); ten=os.path.basename(p)[:-4]
        if not h: print(ten,'vrm0'); continue
        for side in ('left',):
            A=W[h[side+'LowerArm']][:3,3]; B=W[h[side+'Hand']][:3,3]; ax=(B-A)/np.linalg.norm(B-A); L=np.linalg.norm(B-A); out={}
            for me in g.j['meshes']:
                for pr in me['primitives']:
                    P=g.acc(pr['attributes']['POSITION']); m=g.j['materials'][pr['material']]['name']; idx=np.unique(g.acc(pr['indices'])); X=P[idx]-B; t=X@ax; r=np.linalg.norm(X-np.outer(t,ax),axis=1)
                    k=(r<0.3)&(t>-0.06)&(t<0.05)
                    if 'Outline' in m or k.sum()<4: continue
                    c=k&(t>t[k].max()-0.015) if 'CLOTH' in m.upper() or 'Tops' in m or 'Onepice' in m else k&(np.abs(t)<0.012)
                    out[m.replace('N00_','')[:38]]=(round(float(t[k].min()),3),round(float(t[k].max()),3),'r %.3f-%.3f'%(r[c].min() if c.any() else 0,r[c].max() if c.any() else 0))
            print(ten,'L %.2f'%L); [print('   ',k,v) for k,v in out.items()]
