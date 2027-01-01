# thayvai.py : bien the CHI DOI VAI -> thay anh vai trong VRM goc (khong can mo VRoid)
import json,struct,io,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import vai, ds2
T=ds2.TAM
def png(im): b=io.BytesIO(); im.save(b,'PNG'); return b.getvalue()
def lam(ma,nguon):
    k=ds2.BT[ma]; d=open(T+nguon+'.vrm','rb').read(); n=struct.unpack('<I',d[12:16])[0]; J=json.loads(d[20:20+n]); B=d[28+n:]; V=J['bufferViews']
    K=[bytes(B[v.get('byteOffset',0):][:v['byteLength']]) for v in V]; iv=lambda i:J['images'][i]['bufferView']
    dai=vai.dai(*k['dai']); ao=vai.ao(**k['ao']); ao.alpha_composite(dai)
    for m in J['materials']:
        t=m['pbrMetallicRoughness']['baseColorTexture']['index']; i=J['textures'][t]['source']
        if 'Tops_01_CLOTH_01' in m['name']: K[iv(i)]=png(dai)
        if 'Tops_01_CLOTH_02' in m['name']: K[iv(i)]=png(ao)
        if 'Face_00_SKIN' in m['name'] and k.get('muoi'):
            f=Image.open(io.BytesIO(K[iv(i)])).convert('RGBA'); al=f.split()[3]; lay=Image.new('RGBA',(1024,1024),(62,54,48,0)); dr=ImageDraw.Draw(lay); r=np.random.default_rng(9)
            for cx,cy,c,s in((330,650,16,26),(705,690,12,22),(560,350,10,20),(520,575,5,10),(600,850,8,16)):
                for _ in range(c): x,y,q=cx+r.normal(0,s),cy+r.normal(0,s*.55),r.uniform(5,17); dr.ellipse([x-q*1.5,y-q*.7,x+q*1.5,y+q*.7],fill=(62,54,48,105))
            f.alpha_composite(lay.filter(ImageFilter.GaussianBlur(3.5)).resize(f.size)); f.putalpha(al); K[iv(i)]=png(f)
    J['extensions']['VRMC_vrm']['meta']['name']=k['ten']; o=bytearray()
    for v,b in zip(V,K): o+=b'\0'*(-len(o)%4); v['byteOffset']=len(o); v['byteLength']=len(b); o+=b
    o+=b'\0'*(-len(o)%4); J['buffers'][0]['byteLength']=len(o); j=json.dumps(J,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4)
    open(T+ma+'.vrm','wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(o),len(j),0x4E4F534A)+j+struct.pack('<II',len(o),0x4E4942)+bytes(o)); print(ma,'xong')
if __name__=='__main__':
    for a in(('vuong-lam-15t-ao-do','vuong-lam-15t-ao-xam'),('vuong-trac-ao-do','vuong-trac'),('vuong-hao-dong-tu','vuong-hao')): lam(*a)
