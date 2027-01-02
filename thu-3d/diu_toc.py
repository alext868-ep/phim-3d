# diu_toc.py nhan-vat/x.vrm [giu=0.35] [sang=1.0] : làm dịu sọc tóc muối tiêu (nén tương phản + mờ dọc thớ) ngay trong tệp .vrm
import json,struct,sys,io
from PIL import Image, ImageFilter
import numpy as np
p=sys.argv[1]; giu=float(sys.argv[2]) if len(sys.argv)>2 else 0.35; sang=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]
T=set()
for m in j['materials']:
    if 'hair' in m['name'].lower():
        for t in (m.get('pbrMetallicRoughness',{}).get('baseColorTexture'), m.get('extensions',{}).get('VRMC_materials_mtoon',{}).get('shadeMultiplyTexture')):
            if t: T.add(j['textures'][t['index']]['source'])
V={j['images'][i]['bufferView']:i for i in T}; out=b''; 
for k,v in enumerate(j['bufferViews']):
    d=B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
    if k in V:
        q=Image.open(io.BytesIO(d)).convert('RGBA'); a=np.asarray(q).astype(float); r=np.asarray(q.convert('RGB').filter(ImageFilter.GaussianBlur(3))).astype(float)
        w=a[...,3:]>40; tb=(a[...,:3]*w).sum((0,1))/max(w.sum(),1); a[...,:3]=np.clip((tb+(r-tb)*giu)*sang,0,255); f=io.BytesIO(); Image.fromarray(a.astype('uint8'),'RGBA').save(f,'PNG'); d=f.getvalue(); j['images'][V[k]]['mimeType']='image/png'; print('anh',V[k],q.size,tb.round())
    v['byteOffset']=len(out); v['byteLength']=len(d); out+=d+b'\0'*(-len(d)%4)
j['buffers'][0]['byteLength']=len(out); J=json.dumps(j,ensure_ascii=False,separators=(',',':')).encode(); J+=b' '*(-len(J)%4)
open(p,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(J)+len(out))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(out),b'BIN\0')+out)
