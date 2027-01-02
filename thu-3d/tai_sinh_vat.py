# Tải MÔ HÌNH SINH VẬT có giấy phép (xem tai-ve/sinh-vat/GIAY-PHEP.md) + cắt phần dùng cho thú triệu hồi (engine/linhthu.js).
# Không commit mô hình (điều khoản trang nguồn còn mập mờ về phân phối lại dù trang mẫu ghi CC0) — máy nào dựng thì tự chạy:
#   python thu-3d/tai_sinh_vat.py          (mac_tu_chay.sh gọi tự động; đã có thì bỏ qua)
# Ra: thu-3d/tai-ve/sinh-vat/dau-rong.glb — đầu rồng Trung Hoa (sừng hươu, bờm, nanh) ở hệ chuẩn: gáy ở gốc, mõm về +Z (dài 1), trên +Y;
#     2 lưới: "dau" (sọ + hàm trên + sừng + bờm trước) và "ham" (hàm dưới, xoay quanh bản lề ở gốc lưới để há miệng khi gầm).
import json, os, struct, subprocess, sys
import numpy as np

D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, 'tai-ve', 'sinh-vat')
NGUON = {'chinese-dragon.glb': 'https://mint.gg/free-3d-models/download/chinese-dragon.glb',
         'mosquito.glb': 'https://mint.gg/free-3d-models/download/mosquito.glb'}  # Mint free library, CC0 1.0 (trang mẫu 03/01/2027)

# vùng đầu trong mô hình gốc (đo bằng hình chiếu đỉnh, xem sinh-vat.md): gáy N, hướng mõm U (mặt phẳng xz), mõm cách gáy ~0,45 m
N = np.array([0.05, 0.45, 0.0]); U = np.array([-0.937, 0.0, 0.349]); Y_MIN = 0.28; SAU = -0.06
HAM = dict(z0=0.35, y=-0.02)  # hàm dưới: phần trước bản lề (z > z0) và dưới đường miệng (y < y) ở hệ chuẩn — chỉnh theo ảnh kiểm


def doc_glb(p):
    b = open(p, 'rb').read(); L = struct.unpack('<I', b[12:16])[0]; J = json.loads(b[20:20 + L]); o = 20 + L
    bl = struct.unpack('<I', b[o:o + 4])[0]; return J, b[o + 8:o + 8 + bl]


def acc(J, BIN, i):
    a = J['accessors'][i]; bv = J['bufferViews'][a['bufferView']]; n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
    dt = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8}[a['componentType']]
    x = np.frombuffer(BIN, dtype=dt, count=a['count'] * n, offset=bv.get('byteOffset', 0) + a.get('byteOffset', 0)); return x.reshape(-1, n) if n > 1 else x


def ghi_glb(p, J0, BIN0, luoi):
    """luoi: [(ten, P, Nn, UV, I)] — giữ vật liệu/ ảnh của mô hình gốc."""
    buf = bytearray(); bvs = []; accs = []
    def them(arr, target=None):
        while len(buf) % 4: buf.append(0)
        o = len(buf); buf.extend(arr.tobytes()); v = dict(buffer=0, byteOffset=o, byteLength=arr.nbytes)
        if target: v['target'] = target
        bvs.append(v); return len(bvs) - 1
    for im in J0.get('images', []):  # ảnh nhúng
        bv = J0['bufferViews'][im['bufferView']]; o = bv.get('byteOffset', 0); them(np.frombuffer(BIN0[o:o + bv['byteLength']], dtype=np.uint8))
    meshes = []; nodes = []
    for ten, P, Nn, UV, I in luoi:
        a = []
        for arr, typ in ((P, 'VEC3'), (Nn, 'VEC3'), (UV, 'VEC2')):
            arr = np.ascontiguousarray(arr, dtype=np.float32); accs.append(dict(bufferView=them(arr, 34962), componentType=5126, count=len(arr), type=typ, **({'min': arr.min(0).tolist(), 'max': arr.max(0).tolist()} if typ == 'VEC3' and arr is not None else {}))); a.append(len(accs) - 1)
        I = np.ascontiguousarray(I, dtype=np.uint32).ravel(); accs.append(dict(bufferView=them(I, 34963), componentType=5125, count=len(I), type='SCALAR')); a.append(len(accs) - 1)
        meshes.append(dict(name=ten, primitives=[dict(attributes=dict(POSITION=a[0], NORMAL=a[1], TEXCOORD_0=a[2]), indices=a[3], material=0)])); nodes.append(dict(name=ten, mesh=len(meshes) - 1))
    J = dict(asset=dict(version='2.0', generator='tai_sinh_vat.py (phim-addons)'), scene=0, scenes=[dict(nodes=list(range(len(nodes))))], nodes=nodes, meshes=meshes,
             materials=J0['materials'], textures=J0.get('textures', []), samplers=J0.get('samplers', []),
             images=[dict(bufferView=i, mimeType=im.get('mimeType', 'image/png')) for i, im in enumerate(J0.get('images', []))],
             accessors=accs, bufferViews=bvs, buffers=[dict(byteLength=len(buf))])
    js = json.dumps(J).encode(); js += b' ' * ((4 - len(js) % 4) % 4)
    while len(buf) % 4: buf.append(0)
    out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(buf)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(buf), 0x004E4942) + bytes(buf)
    open(p, 'wb').write(out)


def tach_dau(src, dst):
    J, BIN = doc_glb(src); pr = J['meshes'][0]['primitives'][0]
    P = acc(J, BIN, pr['attributes']['POSITION']).astype(np.float64); Nn = acc(J, BIN, pr['attributes']['NORMAL']).astype(np.float64)
    UV = acc(J, BIN, pr['attributes']['TEXCOORD_0']); I = acc(J, BIN, pr['indices']).reshape(-1, 3).astype(np.int64)
    # hệ chuẩn: gốc = gáy, +Z = hướng mõm, +Y lên, dài gáy→mõm = 1
    th = np.arctan2(-U[0], U[2]); c, s = np.cos(th), np.sin(th); R = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    Q = (P - N) @ R.T; Nq = Nn @ R.T
    L = Q[:, 2].max(); Q /= L
    C = Q[I].mean(1); giu = (C[:, 2] > SAU / L) & ((P[I].mean(1))[:, 1] > Y_MIN) & ((C[:, 1] > -0.22) | (C[:, 2] > 0.3))  # bỏ mảnh vuốt/ ngọc dưới gáy
    ham = giu & (C[:, 2] > HAM['z0']) & (C[:, 1] < HAM['y'])
    luoi = []
    for ten, m in (('dau', giu & ~ham), ('ham', ham)):
        T = I[m]; dung = np.unique(T); moi = -np.ones(len(P), np.int64); moi[dung] = np.arange(len(dung))
        q = Q[dung].copy()
        if ten == 'ham': q -= np.array([0, HAM['y'], HAM['z0']])  # gốc lưới hàm = bản lề (engine xoay quanh gốc)
        luoi.append((ten, q, Nq[dung], UV[dung], moi[T]))
        print(f'{ten}: {len(T)} tam giác, {len(dung)} đỉnh, hộp {q.min(0).round(2)} … {q.max(0).round(2)}')
    ghi_glb(dst, J, BIN, luoi); print('→', dst, f'(dài gốc {L:.3f} m)')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for ten, url in NGUON.items():
        p = os.path.join(OUT, ten)
        if not os.path.exists(p):
            print('tải', url); subprocess.run(['curl', '-sSLf', '-o', p, url], check=True)  # urllib bị trang chặn 403 — curl mặc định tải được (Mac/ Win đều có)
    dst = os.path.join(OUT, 'dau-rong.glb')
    if '--lai' in sys.argv or not os.path.exists(dst): tach_dau(os.path.join(OUT, 'chinese-dragon.glb'), dst)
    else: print('đã có', dst)
